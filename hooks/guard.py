#!/usr/bin/env python3
"""PreToolUse guard: hard blocks for dangerous commands, secret files, and commits
without an understanding record. Matcher: Bash|Read|Edit|Write|MultiEdit."""
import json, os, re, shlex, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import read_input, project_dir, gate_ok

SECRET = re.compile(r"(^|/)(\.env(\.[\w.-]+)?|id_(rsa|ed25519|ecdsa)[\w.-]*|[\w.-]+\.(pem|key|p12|pfx)|credentials\.json|\.netrc)$")
SECRET_OK = re.compile(r"(\.env\.(example|sample|template)|\.pub)$")
READERS = {"cat", "less", "more", "head", "tail", "bat", "grep", "rg", "sed", "awk",
           "xxd", "base64", "strings", "od", "hexdump"}
SINGLE_LEVEL_ABS = re.compile(r"^/[\w.-]*/?$")


def is_secret(p):
    return bool(SECRET.search(p)) and not SECRET_OK.search(p)


def git_sub(args):
    i = 0
    while i < len(args):
        a = args[i]
        if a in ("-C", "-c"):
            i += 2
            continue
        if a.startswith("-"):
            i += 1
            continue
        return a, args[i + 1:]
    return "", []


def check_bash(cmd, pdir):
    deny, ask = [], []
    if re.search(r"\b(curl|wget)\b[^|;&\n]*\|\s*(sudo\s+)?(ba|z|da)?sh\b", cmd):
        deny.append("Piping a download into a shell is blocked. Download, read, then run.")
    if re.search(r"\bchmod\s+(-[a-zA-Z]+\s+)*(a\+rwx|0?777)\b", cmd):
        deny.append("chmod 777 is blocked.")
    if re.search(r"\bmkfs(\.\w+)?\b|\bdd\b[^|;&\n]*\bof=/dev/|>\s*/dev/(sd|nvme|disk)", cmd):
        deny.append("Writing to disks or devices is blocked.")
    if re.search(r"(?i)\b(drop\s+(database|table|schema)|truncate\s+table)\b", cmd):
        ask.append("Destructive SQL: confirm with the user.")
    for seg in re.split(r"\s*(?:&&|\|\||;|\n)\s*", cmd):
        if not seg.strip():
            continue
        try:
            t = shlex.split(seg)
        except ValueError:
            t = seg.split()
        while t and re.fullmatch(r"\w+=\S*", t[0]):
            t = t[1:]
        if not t:
            continue
        if t[0] == "sudo":
            ask.append("sudo needs the user's OK.")
            t = t[1:]
            if not t:
                continue
        c = t[0]
        if c in READERS and any(is_secret(x) for x in t[1:]):
            deny.append("Reading secret files (.env, keys) is blocked. Ask the user to handle secrets.")
        if c == "rm":
            flags = [x for x in t[1:] if x.startswith("-")]
            targets = [x for x in t[1:] if not x.startswith("-")]
            if any("r" in f.lower() for f in flags if not f.startswith("--")) or "--recursive" in flags:
                if any(x in ("/", "~", "~/", "$HOME", "/*", "~/*", "..", "../") or SINGLE_LEVEL_ABS.match(x) for x in targets):
                    deny.append("Recursive delete of a root, home or system path is blocked.")
                elif any(x in (".", "./", "*") for x in targets):
                    ask.append("Recursive delete of the whole working directory: confirm with the user.")
        if c == "git":
            sub, rest = git_sub(t[1:])
            if "--no-verify" in rest:
                deny.append("--no-verify skips hooks and is blocked.")
            if sub == "push":
                force = any(a == "--force" or re.fullmatch(r"-[a-zA-Z]*f[a-zA-Z]*", a) or a.startswith("+") for a in rest)
                if force:
                    deny.append("Force push is blocked. Use --force-with-lease and ask the user.")
                else:
                    ask.append("git push needs the user's OK.")
            elif sub == "reset" and "--hard" in rest:
                ask.append("git reset --hard discards work: confirm with the user.")
            elif sub == "clean" and any(re.fullmatch(r"-[a-zA-Z]*f[a-zA-Z]*", a) or a == "--force" for a in rest):
                ask.append("git clean deletes untracked files: confirm with the user.")
            elif sub in ("checkout", "restore") and "." in rest:
                ask.append("This discards working-tree changes: confirm with the user.")
            elif sub == "branch" and "-D" in rest:
                ask.append("Force-deleting a branch: confirm with the user.")
            elif sub == "commit" and not gate_ok(pdir):
                deny.append(gate_message())
        if c == "gh" and t[1:3] == ["pr", "create"] and not gate_ok(pdir):
            deny.append(gate_message())
    return deny, ask


def gate_message():
    return ("Understanding gate: PLAN.md exists but there is no explain-back/quiz record newer than it "
            "in .claude/understanding/. Run the explain-back and quiz skills with the user, "
            "or ask the user whether to skip them. Do not create the record yourself.")


def main():
    data = read_input()
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}
    pdir = project_dir(data)
    deny, ask = [], []
    if tool == "Bash":
        deny, ask = check_bash(ti.get("command", ""), pdir)
    elif tool in ("Read", "Edit", "Write", "MultiEdit"):
        p = ti.get("file_path") or ti.get("path") or ""
        if p and is_secret(p):
            deny.append(f"{os.path.basename(p)} looks like a secret file. Ask the user to handle it.")
    if deny:
        decision, reason = "deny", " ".join(dict.fromkeys(deny))
    elif ask:
        decision, reason = "ask", " ".join(dict.fromkeys(ask))
    else:
        return
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason}}))


try:
    main()
except Exception:
    pass
sys.exit(0)
