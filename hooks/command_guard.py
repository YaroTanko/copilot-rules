"""Copilot preToolUse hook: ask before shell commands that change something outside this machine.

A safety catch, not a sandbox: it reads the command line, not the scripts the command runs.
Any error exits non-zero, and Copilot then denies the command.
"""
import json
import re
import sys

RULES = [
    ("git push", r"\bgit(\.exe)?\s+(-\S+\s+(\S+\s+)?)*push\b"),
    ("Terraform", r"\b(terraform|tofu|terragrunt)(\.exe)?\s.*\b(apply|destroy|import|taint|untaint|state|force-unlock)\b"),
    ("AWS", r"\baws(\.exe|\.cmd)?\s"),
    ("Azure", r"\baz(\.cmd)?\s"),
    ("Kubernetes", r"\bkubectl(\.exe)?\s"),
    ("GitHub / GitLab", r"\b(gh|glab)(\.exe)?\s+(pr|mr|issue|release|repo|api|workflow|secret)\b"),
    ("Jira", r"\b(jira|acli)(\.exe)?\s"),
    ("HTTP request", r"\b(curl|wget|iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\b"),
]


def main():
    event = json.load(sys.stdin)
    args = event["toolArgs"]
    if isinstance(args, str):
        args = json.loads(args)
    command = args["command"].replace("\\\n", " ")
    found = [name for name, rule in RULES if re.search(rule, command, re.IGNORECASE)]
    if found:
        reason = "Needs the user's approval: " + ", ".join(found)
        print(json.dumps({"permissionDecision": "ask", "permissionDecisionReason": reason}))
    else:
        print("{}")


main()
