#!/usr/bin/env python3
"""HK-02 - PreToolUse (Bash). LAB-06 06.6.6.

All roles: block force push, push to protected branches or tags, gh pr
merge/review, gh release, gh workflow run, mutating gh api calls, Git identity
changes, --no-verify, reads of secret files, piping downloads into a shell,
and shell writes to governed paths.

independent-qa / security-reviewer additionally: block mutating Git commands
(commit, push, reset, checkout other than the candidate SHA, ...), package
installs, and shell writes outside .evidence-out/.

spec-analyst / solution-architect / documentation-engineer (ADR-0004 §3): an
allowlist. Read-only inspection commands; git status/diff/log/show, branch
creation, add, commit, and push only on the role's own branch class; gh issue
view/list/comment and gh pr create/view/list/checks/status/diff. No shell
writes (files change only through Write/Edit and HK-03), no wrappers, no
nested shells.

This is command-text analysis: a strong first barrier, not a guarantee.
LAB-07 (identities, rulesets, required checks) is the backstop.
"""
import os
import re
import shlex
import sys

sys.dont_write_bytecode = True  # keep .claude/hooks free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import factory_common as fc  # noqa: E402
except Exception as exc:  # fail closed even if onFailure is not honored
    sys.stderr.write("QuantumSky_Lab factory control: hook library unavailable (%s); blocked\n" % exc)
    sys.exit(2)

WRAPPERS = {"sudo", "env", "command", "exec", "nohup", "time", "nice", "xargs", "builtin"}
SHELLS = {"sh", "bash", "zsh", "dash", "ksh"}
GIT_OPTS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--exec-path"}
REVIEW_GIT_MUTATING = {
    "commit", "push", "reset", "switch", "rebase", "merge", "cherry-pick", "revert",
    "am", "apply", "stash", "tag", "branch", "restore", "clean", "rm", "mv", "pull",
    "add", "notes", "replace", "update-ref", "filter-branch", "gc", "worktree",
}
INSTALLERS = [
    ("pip", "install"), ("pip3", "install"), ("pipx", "install"), ("uv", "pip"), ("uv", "add"),
    ("uv", "sync"), ("poetry", "add"), ("poetry", "install"), ("npm", "install"), ("npm", "i"),
    ("npm", "ci"), ("npm", "add"), ("yarn", "add"), ("yarn", "install"), ("pnpm", "add"),
    ("pnpm", "install"), ("pnpm", "i"), ("gem", "install"), ("go", "install"), ("go", "get"),
    ("cargo", "install"), ("cargo", "add"), ("brew", "install"), ("apt", "install"),
    ("apt-get", "install"), ("conda", "install"), ("mamba", "install"),
]
WRITE_ALL_ARGS = {"rm", "rmdir", "touch", "mkdir", "truncate", "chmod", "chown", "ln", "unlink", "tee"}
WRITE_LAST_ARG = {"cp", "mv", "install", "rsync"}
SAFE_ENV_SUFFIXES = (".example", ".sample", ".template", ".dist")
REVIEW_WRITABLE_ABS = ("/tmp/", "/private/tmp/", "/dev/null", "/dev/stdout", "/dev/stderr")

DOC_READONLY = {
    "ls", "cat", "head", "tail", "grep", "wc", "pwd", "echo", "printf", "sort",
    "diff", "which", "true", "test", "stat", "file", "basename", "dirname", "cut", "tr", "jq", "find",
}

DOC_GIT_READ = {"status", "diff", "log", "show", "rev-parse", "ls-files", "blame", "fetch", "pull"}
DOC_GH = {("issue", "view"), ("issue", "list"), ("issue", "comment"), ("pr", "create"), ("pr", "view"),
          ("pr", "list"), ("pr", "checks"), ("pr", "status"), ("pr", "diff")}
FIND_ACTIONS = {"-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fprint0", "-fprintf", "-fls"}

PIPE_TO_SHELL = re.compile(
    r"\b(curl|wget|fetch)\b[^\n;&]*\|\s*(sudo\s+)?(env\s+)?((ba|z|da|k)?sh|python[0-9.]*|perl|ruby|node)\b"
)
PROCESS_SUB_SHELL = re.compile(r"\b(ba|z|da|k)?sh\s+<\(\s*(curl|wget)\b")
GIT_IDENTITY_ENV = re.compile(r"\bGIT_(AUTHOR|COMMITTER)_(NAME|EMAIL)\s*=")
REDIRECT = re.compile(r"(?:^|[^<>&0-9])(?:[0-9]?>>?|&>>?)\s*([^\s;&|<>]+)")
SEPARATORS = re.compile(r"\|\||&&|;|\||\n|\$\(|`|\)")


class Ctx:
    def __init__(self, data, role, root):
        self.data, self.role, self.root = data, role, root
        self.review = role in fc.REVIEW_ROLES
        self.doc = role in fc.DOC_ROLE_BRANCHES
        self.candidate = ""

    def deny(self, reason):
        fc.deny(reason, self.data, tool_name="Bash")


# ---------------------------------------------------------------- helpers

def split_segments(cmd):
    return [s.strip() for s in SEPARATORS.split(cmd) if s.strip()]


def tokenize(seg):
    try:
        return shlex.split(seg, posix=True)
    except ValueError:
        return seg.split()


def strip_prefix(tokens):
    """Drop leading VAR=value assignments and wrappers (sudo, env, xargs, ...)."""
    i = 0
    while i < len(tokens):
        t = tokens[i]
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", t):
            i += 1
        elif os.path.basename(t) in WRAPPERS:
            i += 1
            while i < len(tokens) and tokens[i].startswith("-"):
                i += 1
        else:
            break
    return tokens[i:]


def nonflags(args):
    return [a for a in args if a and not a.startswith("-")]


def is_secret_path(tok):
    t = tok.lstrip("<>").strip("'\"")
    if not t:
        return False
    base = os.path.basename(t.rstrip("/"))
    if base == ".env" or (base.startswith(".env.") and not base.endswith(SAFE_ENV_SUFFIXES)):
        return True
    norm = "/" + t.replace("\\", "/")
    markers = ("/secrets/", "/.ssh/", "/.aws/", "/.config/gh/", "/.gnupg/")
    if any(m in norm + "/" for m in markers):
        return True
    return base in {".netrc", "id_rsa", "id_ed25519", "id_ecdsa", "credentials.json", ".pypirc"}


def check_write_target(ctx, target):
    t = target.strip("'\"")
    if not t or t.startswith("&") or t.startswith("$"):
        return
    if ctx.review:
        if t.startswith(REVIEW_WRITABLE_ABS) or t in ("/dev/null",):
            return
        rel = fc.rel_path(t, ctx.root)
        if rel is None or not fc.match(rel, ".evidence-out/**"):
            ctx.deny("review roles may write only to .evidence-out/ (target: %s)" % t)
        return
    if ctx.doc:
        if t != "/dev/null":
            ctx.deny("role '%s' may not write files from the shell (target: %s); use Write/Edit (ADR-0004)"
                     % (ctx.role, t))
        return
    rel = fc.rel_path(t, ctx.root)
    if rel is not None and fc.is_governed(rel):
        ctx.deny("shell write to governed path '%s' (LAB-06 06.8.3)" % rel)


# ---------------------------------------------------------------- command checks

def check_git(ctx, args):
    i, sub = 0, None
    while i < len(args):
        a = args[i]
        if a in GIT_OPTS_WITH_VALUE:
            if a == "-c" and i + 1 < len(args) and re.match(r"user\.", args[i + 1], re.I):
                ctx.deny("changing the Git identity is not permitted (D3)")
            i += 2
            continue
        if a.startswith("--") and "=" in a:
            i += 1
            continue
        if a.startswith("-"):
            i += 1
            continue
        sub = a
        break
    if sub is None:
        return
    rest = args[i + 1:]

    if "--no-verify" in rest:
        ctx.deny("--no-verify is not permitted")

    if sub == "config":
        if any(re.search(r"\buser\.(name|email|signingkey)\b", a, re.I) for a in rest):
            ctx.deny("changing the Git identity is not permitted (D3)")
    if sub == "commit" and any(a == "--author" or a.startswith("--author=") for a in rest):
        ctx.deny("overriding the commit author is not permitted (D3)")

    if sub == "push":
        check_push(ctx, rest)

    if ctx.review:
        if sub in REVIEW_GIT_MUTATING:
            ctx.deny("'git %s' is not permitted in a review session (D5)" % sub)
        if sub == "checkout":
            targets = [a for a in nonflags(rest)]
            if "--" in rest or not targets or not all(
                ctx.candidate and len(t) >= 7 and ctx.candidate.startswith(t) for t in targets
            ):
                ctx.deny("review sessions may only check out the candidate SHA (D5)")
    else:
        if sub in ("rm", "mv"):
            for a in nonflags(rest):
                check_write_target(ctx, a)


def check_push(ctx, rest):
    force_flags = ("--force", "-f", "--force-with-lease", "--force-if-includes", "--mirror")
    for a in rest:
        if a in force_flags or a.startswith("--force"):
            ctx.deny("force push is not permitted")
        if a in ("--delete", "-d", "--tags", "--all", "--prune"):
            ctx.deny("'git push %s' is not permitted for agents" % a)
    refs = nonflags(rest)[1:]  # first non-flag argument is the remote
    if any(r.startswith("+") for r in refs):
        ctx.deny("force push (+refspec) is not permitted")
    if not refs:
        branch = fc.current_branch(ctx.root)
        if branch in fc.PROTECTED_BRANCHES or not branch:
            ctx.deny("push from '%s' is not permitted; push only task branches" % (branch or "detached HEAD"))
        return
    for r in refs:
        dst = r.split(":", 1)[1] if ":" in r else r
        if dst in ("HEAD", "@"):
            dst = fc.current_branch(ctx.root)
        dst = re.sub(r"^refs/heads/", "", dst)
        if dst.startswith("refs/tags/") or re.match(r"^v[0-9]", dst):
            ctx.deny("pushing tags is reserved to the Human Owner and the release workflow (R-TAG)")
        if dst in fc.PROTECTED_BRANCHES or dst == "":
            ctx.deny("push to protected branch '%s' is not permitted" % (dst or r))


def check_gh(ctx, args):
    a = nonflags(args)
    if not a:
        return
    if a[0] == "pr" and len(a) > 1 and a[1] in ("merge", "review"):
        ctx.deny("'gh pr %s' is reserved to the Human Owner (AP-6)" % a[1])
    if a[0] == "release":
        ctx.deny("'gh release' is reserved to the Human Owner and the release workflow (AP-8)")
    if a[0] == "workflow" and len(a) > 1 and a[1] == "run":
        ctx.deny("'gh workflow run' is not permitted for agents")
    if a[0] in ("auth", "secret", "variable", "ruleset"):
        ctx.deny("'gh %s' is not permitted for agents" % a[0])
    if a[0] == "api":
        for i, t in enumerate(args):
            m = None
            if t in ("-X", "--method") and i + 1 < len(args):
                m = args[i + 1]
            elif t.startswith("--method="):
                m = t.split("=", 1)[1]
            elif t.startswith("-X") and len(t) > 2:
                m = t[2:]
            if m and m.upper() != "GET":
                ctx.deny("mutating 'gh api' calls are not permitted for agents")
        if any(t in ("-f", "-F", "--field", "--raw-field", "--input") or t.startswith(("--field=", "--raw-field="))
               for t in args):
            ctx.deny("'gh api' with request fields (implicit POST) is not permitted for agents")


def _git_sub(args):
    i = 0
    while i < len(args):
        a = args[i]
        if a in GIT_OPTS_WITH_VALUE:
            i += 2
        elif a.startswith("-"):
            i += 1
        else:
            return a, args[i + 1:], args[:i]
    return None, [], args


def check_doc_segment(ctx, tokens):
    """Allowlist for document roles (ADR-0004 §3). Called before the generic checks."""
    i = 0
    while i < len(tokens) and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tokens[i]):
        i += 1
    tokens = tokens[i:]
    if not tokens:
        return
    prog = os.path.basename(tokens[0])
    args = tokens[1:]
    if prog in DOC_READONLY:
        if prog in ("sort", "diff") and any(a == "-o" or a.startswith("--output") for a in args):
            ctx.deny("'%s' writing an output file is not permitted for role '%s'" % (prog, ctx.role))
        if prog == "find" and any(a in FIND_ACTIONS for a in args):
            ctx.deny("'find %s' is not permitted for role '%s'" % (" ".join(a for a in args if a in FIND_ACTIONS),
                                                                  ctx.role))
        return
    if prog == "git":
        sub, rest, opts = _git_sub(args)
        if opts:
            ctx.deny("git global options are not permitted for role '%s'" % ctx.role)
        if any(a.startswith("--output") for a in rest):
            ctx.deny("'git %s --output' is not permitted for role '%s'" % (sub, ctx.role))
        if sub is None or sub in DOC_GIT_READ:
            return
        branch = fc.current_branch(ctx.root)
        if sub == "branch":
            if all(a in ("--show-current", "-a", "-r", "--list", "-v", "-vv") for a in rest):
                return
            ctx.deny("'git branch %s' is not permitted; create branches with 'git switch -c'" % " ".join(rest))
        if sub == "remote":
            if rest in ([], ["-v"]):
                return
            ctx.deny("'git remote %s' is not permitted" % " ".join(rest))
        if sub == "switch":
            if len(rest) == 2 and rest[0] in ("-c", "--create"):
                target = rest[1]
            elif len(rest) == 1 and not rest[0].startswith("-"):
                target = rest[0]
                if target in ("main", "master"):
                    return
            else:
                ctx.deny("'git switch %s' is not permitted (use 'git switch -c <branch>')" % " ".join(rest))
            if not fc.doc_branch_allowed(ctx.role, target):
                ctx.deny("role '%s' may not use branch '%s' (ADR-0004: %s)"
                         % (ctx.role, target, " or ".join(fc.DOC_ROLE_BRANCHES[ctx.role])))
            return
        if sub in ("add", "commit"):
            if not fc.doc_branch_allowed(ctx.role, branch):
                ctx.deny("'git %s' on branch '%s' is not permitted for role '%s'; switch to its own branch first"
                         % (sub, branch or "detached HEAD", ctx.role))
            if sub == "commit" and any(a in ("--amend",) for a in rest):
                ctx.deny("'git commit --amend' is not permitted for role '%s'" % ctx.role)
            return
        if sub == "push":
            refs = nonflags(rest)[1:]
            targets = [re.sub(r"^refs/heads/", "", r.split(":", 1)[-1]) for r in refs] or [branch]
            for t in targets:
                if t in ("HEAD", "@"):
                    t = branch
                if not fc.doc_branch_allowed(ctx.role, t):
                    ctx.deny("role '%s' may push only its own branch class, not '%s' (ADR-0004)" % (ctx.role, t))
            return
        ctx.deny("'git %s' is not permitted for role '%s'" % (sub, ctx.role))
    if prog == "gh":
        a = nonflags(args)
        if tuple(a[:2]) in DOC_GH:
            return
        ctx.deny("'gh %s' is not permitted for role '%s'" % (" ".join(a[:2]), ctx.role))
    ctx.deny("command '%s' is not permitted for role '%s' (read-only allowlist, ADR-0004)" % (prog, ctx.role))


DOC_OPERATORS = {";", "&&", "||", "|", "&", "(", ")", ";;", "|&"}
DOC_REDIRECTS = {">", ">>", ">|", "&>", "&>>", ">&", "<>"}


def _outside_single_quotes(cmd):
    """The command text with single-quoted parts removed (bash expands nothing inside them)."""
    out, quoted = [], False
    for ch in cmd:
        if ch == "'":
            quoted = not quoted
        elif not quoted:
            out.append(ch)
    return "".join(out)


def doc_segments(ctx, cmd):
    """Quote-aware split for document roles. Command substitution, heredocs, and output
    redirection (other than to /dev/null) are refused outright."""
    bare = _outside_single_quotes(cmd)
    if "$(" in bare or "`" in bare or "<(" in bare or ">(" in bare:
        ctx.deny("command substitution is not permitted for role '%s'; write commit messages with "
                 "plain -m '...' options (ADR-0004)" % ctx.role)
    segments = []
    for line in re.split(r"\n", cmd):
        if not line.strip():
            continue
        lex = shlex.shlex(line, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        try:
            toks = list(lex)
        except ValueError:
            ctx.deny("command could not be parsed (unbalanced quotes; for a multi-line commit message use several -m options)")
        cur, i = [], 0
        while i < len(toks):
            t = toks[i]
            if t in DOC_OPERATORS:
                if cur:
                    segments.append(cur)
                cur = []
            elif t in ("<<", "<<<", "<<-"):
                ctx.deny("heredocs are not permitted for role '%s' (ADR-0004)" % ctx.role)
            elif t in DOC_REDIRECTS or (t.startswith(">") and set(t) <= set(">&|")):
                nxt = toks[i + 1] if i + 1 < len(toks) else ""
                if t == ">&" and re.match(r"^[0-9]$", nxt):
                    i += 1
                elif nxt != "/dev/null":
                    ctx.deny("role '%s' may not write files from the shell (target: %s); use Write/Edit "
                             "(ADR-0004)" % (ctx.role, nxt or "?"))
                else:
                    i += 1
                if cur and re.match(r"^[0-9]$", cur[-1]):
                    cur.pop()
            elif t == "<":
                i += 1  # input redirection: the next token is a file that is only read
            else:
                cur.append(t)
            i += 1
        if cur:
            segments.append(cur)
    return segments


def check_segment(ctx, seg, depth=0):
    for target in REDIRECT.findall(seg):
        check_write_target(ctx, target)
    check_tokens(ctx, tokenize(seg), depth)


def check_tokens(ctx, tokens, depth=0):
    tokens = strip_prefix(tokens)
    if not tokens:
        return
    for t in tokens:
        if is_secret_path(t):
            ctx.deny("reading or handling secret files is not permitted (%s)" % t)
    prog = os.path.basename(tokens[0])
    args = tokens[1:]

    if prog in SHELLS and "-c" in args and depth < 3:
        idx = args.index("-c")
        if idx + 1 < len(args):
            for s in split_segments(args[idx + 1]):
                check_segment(ctx, s, depth + 1)
    if prog == "eval" and depth < 3:
        for s in split_segments(" ".join(args)):
            check_segment(ctx, s, depth + 1)

    if prog == "git":
        check_git(ctx, args)
    elif prog == "gh":
        check_gh(ctx, args)

    if prog in WRITE_ALL_ARGS:
        for a in nonflags(args):
            check_write_target(ctx, a)
    elif prog in WRITE_LAST_ARG and nonflags(args):
        # mv and rsync --remove-source-files also change their sources
        targets = nonflags(args) if (prog == "mv" or "--remove-source-files" in args) else nonflags(args)[-1:]
        for a in targets:
            check_write_target(ctx, a)
    elif prog in ("sed", "perl") and any(a == "-i" or (a.startswith("-") and "i" in a[1:] and not a.startswith("--"))
                                          for a in args):
        if ctx.review:
            ctx.deny("in-place file edits are not permitted in a review session")
        for a in nonflags(args)[1:]:
            check_write_target(ctx, a)

    if ctx.review:
        for p, s in INSTALLERS:
            if prog == p and s in args[:2]:
                ctx.deny("package installation is not permitted in a review session")
        if prog in ("python", "python3") and args[:2] == ["-m", "pip"] and "install" in args:
            ctx.deny("package installation is not permitted in a review session")


def main():
    data = fc.read_input()
    if data is None:
        fc.deny("malformed hook input (fail closed)")
    role, known = fc.resolve_role(data)
    if not known:
        fc.deny("unknown agent_type '%s' (fail closed)" % role, data, tool_name="Bash")
    tin = data.get("tool_input")
    cmd = tin.get("command") if isinstance(tin, dict) else None
    if not isinstance(cmd, str):
        fc.deny("no command in tool_input (fail closed)", data, tool_name="Bash")

    root = fc.project_dir(data)
    ctx = Ctx(data, role, root)
    if ctx.review:
        ok, why = fc.qa_context_valid(root, data.get("session_id"))
        if not ok:
            ctx.deny(why + "; all tools are denied in this review session")
        ctx.candidate = fc.head_sha(root)

    flat = " ".join(cmd.split())
    if PIPE_TO_SHELL.search(flat) or PROCESS_SUB_SHELL.search(flat):
        ctx.deny("piping a download into an interpreter is not permitted")
    if GIT_IDENTITY_ENV.search(flat):
        ctx.deny("overriding the Git identity through environment variables is not permitted (D3)")

    if ctx.doc:
        # Document roles: quote-aware allowlist first, then the generic checks on the same segments.
        for tokens in doc_segments(ctx, cmd):
            check_doc_segment(ctx, tokens)
            check_tokens(ctx, tokens)
        sys.exit(0)
    for seg in split_segments(cmd):
        check_segment(ctx, seg)
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:  # fail closed (LAB-06 06.6.6)
        sys.stderr.write("QuantumSky_Lab factory control: hook error (%s); blocked\n" % exc)
        sys.exit(2)
