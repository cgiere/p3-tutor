"""PreToolUse guard: keep the answer keys in keys/ away from the main conversation.

Claude Code runs this before every Read, Grep, Glob, Bash and PowerShell call
(tutor/.claude/settings.json) and sends the call as JSON on stdin.
A call from a subagent named in ALLOWED_AGENTS goes ahead; inside a subagent the
input carries agent_type, and in the main conversation it does not.
Any other call that reaches keys/ is blocked: exit 2, with the reason on stderr,
which the model sees. Everything else exits 0.
The script decides on purpose in every case: input it cannot read is blocked too,
and the hook's entry sets "onFailure": "block" for the case where it cannot run.
"""

import fnmatch
import json
import os
import re
import shlex
import sys

ALLOWED_AGENTS = {"grader"}
KEYS = "keys"

BLOCK_MESSAGE = (
    "Blocked by the keys guard: {what} would reach keys/, which holds the answer keys. "
    "The main conversation never reads keys/; grading happens in the grader subagent, "
    "so start the grader to grade a submission. {hint}"
)


def block(what, hint=""):
    sys.stderr.write(BLOCK_MESSAGE.format(what=what, hint=hint).strip() + "\n")
    sys.exit(2)


def allow():
    sys.exit(0)


def norm(path):
    """Lower-case, forward-slash, absolute, symlink-free form of a path.

    Lower case, because macOS and Windows file systems usually ignore case,
    so Keys/0001.json opens keys/0001.json.
    """
    path = os.path.realpath(os.path.expanduser(path))
    return path.replace("\\", "/").rstrip("/").lower()


def resolve(path, root):
    path = str(path).replace("\\", "/")
    if not os.path.isabs(path):
        path = os.path.join(root, path)
    return norm(path)


def inside(path, folder):
    return path == folder or path.startswith(folder + "/")


def names_keys(text):
    """True when a path or pattern names keys/ or could match it as a glob."""
    for part in re.split(r"[/\\]+", str(text).lower()):
        if not part:
            continue
        if part == KEYS:
            return True
        if any(c in part for c in "*?[") and part not in ("**",) and fnmatch.fnmatch(KEYS, part):
            return True
    return False


def check_read(tool_input, root, keys_dir):
    path = tool_input.get("file_path") or tool_input.get("path") or ""
    if path and (inside(resolve(path, root), keys_dir) or names_keys(path)):
        block("this Read of " + str(path))


def check_glob(tool_input, root, keys_dir):
    path = tool_input.get("path") or ""
    pattern = tool_input.get("pattern") or ""
    if path and inside(resolve(path, root), keys_dir):
        block("this Glob in " + str(path))
    if names_keys(pattern) or names_keys(path):
        block("this Glob for " + str(pattern))


def check_grep(tool_input, root, keys_dir):
    # Grep returns file contents, or which files match a pattern, so a search whose
    # scope holds keys/ (the workspace root, for example) can leak a key as surely as
    # a search inside it: block both, and ask for a narrower path.
    path = tool_input.get("path") or "."
    glob = tool_input.get("glob") or ""
    scope = resolve(path, root)
    hint = "Search a folder that does not hold keys/, such as lessons/ or quizzes/."
    if names_keys(path) or names_keys(glob) or inside(scope, keys_dir):
        block("this Grep of " + str(path), hint)
    if inside(keys_dir, scope):
        block("this Grep over " + str(path) + ", which includes keys/,", hint)


RECURSIVE = re.compile(r"(^|[\s;|&(])(grep\s+[^;|&]*-\w*[rR]\w*|rg|ag|ack|git\s+grep|select-string\s+[^;|&]*-recurse|gci\s+[^;|&]*-recurse|get-childitem\s+[^;|&]*-recurse)\b", re.I)


def check_shell(tool_input, root, keys_dir, tool):
    command = str(tool_input.get("command") or "")
    lowered = command.lower()
    # Any mention of keys, however it is quoted or joined into a path.
    if KEYS in lowered:
        block("this " + tool + " command")
    # A glob that could expand to keys/, such as */0001.json or k??s/.
    try:
        tokens = shlex.split(command, posix=True)
    except ValueError:
        tokens = command.split()
    for token in tokens:
        if any(c in token for c in "*?[") and names_keys(token):
            block("this " + tool + " command's pattern " + token)
    # A recursive search over the workspace reads keys/ along with everything else.
    if RECURSIVE.search(command):
        block(
            "this recursive search",
            "Search a folder that does not hold keys/, such as lessons/ or quizzes/, without -r over the workspace.",
        )
    # A name built at run time can spell keys without the word appearing.
    if re.search(r"\$\(|`|\$\{|\\x[0-9a-f]{2}|printf|\[char\]|-join", command, re.I) and re.search(
        r"k.{0,12}e.{0,12}y.{0,12}s", lowered
    ):
        block("this " + tool + " command, which may build the name keys at run time")


def main():
    try:
        data = json.loads(sys.stdin.read() or "{}")
        if not isinstance(data, dict):
            raise ValueError("not an object")
    except Exception:
        block("a tool call whose hook input could not be read")
        return

    if data.get("agent_type") in ALLOWED_AGENTS:
        allow()

    tool = data.get("tool_name") or ""
    tool_input = data.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        block("a " + str(tool) + " call whose input could not be read")

    root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
    keys_dir = norm(os.path.join(root, KEYS))

    if tool == "Read":
        check_read(tool_input, root, keys_dir)
    elif tool == "Glob":
        check_glob(tool_input, root, keys_dir)
    elif tool == "Grep":
        check_grep(tool_input, root, keys_dir)
    elif tool in ("Bash", "PowerShell"):
        check_shell(tool_input, root, keys_dir, tool)
    allow()


if __name__ == "__main__":
    main()
