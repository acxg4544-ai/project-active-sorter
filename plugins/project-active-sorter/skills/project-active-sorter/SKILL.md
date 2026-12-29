---
name: project-active-sorter
description: Set up or use a sticky Working (작업 중) section in the Codex desktop sidebar; promote only the current project, and move it down only when explicitly requested.
---

# Project Active Sorter

A user-turn-triggered workflow, not a live UI extension. Use supported Codex app tools only. Do not edit application files, access app IPC directly, simulate input, or read unrelated chat content. Do not alter project folders, files, titles, or individual chats.

## Explicit setup

1. Call `list_threads(mode=recent,limit=50)` and inspect sidebar preferences and sections. Explain if native app tools are unavailable. If grouping is not project, ask before changing it.
2. Use an existing unique custom section named Working or 작업 중. If neither exists, explicitly create a section named Working (or 작업 중 for a Korean-speaking user). If both or duplicates exist, ask which one. Do not overwrite sections.
3. If the user asks to position it on top, reorder sidebar sections using the created section ID, preserving the relative order of all other custom sections and built-ins. Verify with a fresh list. Move projects only on a new task or if explicitly asked.

## Automatic promotion

Use the hook's session ID to match the current thread exactly; if unavailable, match the current working directory to a unique project ID. Only promote when the current thread is known active and its project is in the default Projects or Pinned section. Extract exact `codex:project:` keys from the returned section membership. Skip if grouping is not project, a host is unavailable, the section is missing, or the user opts out. Move this project once with `move_project_to_sidebar_section` and verify the new section membership. If already in Working, do nothing. Never promote unrelated active projects merely because they are running; the user may have manually removed them.

The project stays in Working on completion, idle state, interruption, and future turns. Do not automatically demote. An explicit manual removal moves it out of the section; a later new work prompt in that project may promote it again. If the user requests demotion or asks not to sort, skip promotion.

## Manual removal

When the user explicitly asks to move a named or current project out of Working, identify it uniquely. Use `move_project_to_sidebar_section` with `sectionId:null` to return to Projects, or `sectionId:"pinned"` to return to Pinned. Ask which if unspecified. Verify the new location. Do not remove/archive/delete project or chat data. The built-in “Remove from [section]” UI can also move an item out of a custom section; it may not restore prior pinned membership automatically.

No custom button is injected into the native sidebar. No scheduled polling, background process, network request, credential access, or additional service is required by the hook itself. The agent's ordinary tool calls may use model time and usage.
