"""Return advisory Codex context on a user turn. No I/O besides stdin/stdout."""
import json
import os
import re
import sys

def main():
    try:
        event = json.load(sys.stdin)
    except (ValueError, OSError):
        return
    if not isinstance(event, dict):
        return
    if event.get("hook_event_name") != "UserPromptSubmit" or not event.get("cwd"):
        return
    if os.environ.get("PROJECT_ACTIVE_SORTER_DISABLED") == "1":
        return
    sid = event.get("session_id", "")
    suffix = (" Current session ID: " + sid + ".") if isinstance(sid, str) and re.fullmatch(r"[0-9a-fA-F-]{36}", sid) else ""
    message = (
        "Project Active Sorter: before substantive local project work, if native Codex app tools exist, "
        "call list_threads(mode=recent,limit=50). Identify this active thread's exact project ID (session ID or unique exact cwd match). "
        "If the project is in default Projects or Pinned and a unique existing Working or 작업 중 section exists, "
        "call move_project_to_sidebar_section once for that project with the section ID and verify. "
        "Do not move any other project, create sections, change preferences, or demote on completion. "
        "Skip if the user requests demotion, not project work, already in Working, unavailable, or uncertain. "
        "Continue the real request quietly. See project-active-sorter skill for setup and manual moves." + suffix
    )
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": message}}, ensure_ascii=True))

if __name__ == "__main__":
    main()
