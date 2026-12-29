# Project Active Sorter

A local Codex plugin for a **sticky Working section**. Start work in a project and the agent can move that project to the top-level Working section. When work finishes, the project stays visible until you manually move it out. No changes are made to project files or chats.

## Install

**Requirements:** Codex desktop with local project grouping, custom sections, local plugin hooks, and its built-in app tools. Python 3 must be available on your PATH (`python` on Windows, `python3` elsewhere). The original workflow was exercised on Windows; other platforms have not been end-to-end tested.

1. In a terminal, add this repository's marketplace, then install the plugin:
   ```sh
   codex plugin marketplace add https://github.com/acxg4544-ai/project-active-sorter.git
   codex plugin add project-active-sorter@active-project-tools
   ```
2. Refresh Codex or start a new local chat. Open Settings → Hooks (or Review hooks in the composer), inspect the Project Active Sorter hook, and trust it if you choose. Do not bypass hook trust. The plugin runs only when it is enabled and the hook is trusted.
3. Ask Codex: **“Set up Project Active Sorter. Put a Working section at the top.”** This creates/reuses a custom section, without deleting existing sections or automatically moving completed projects.
4. Give a registered project a new substantive task. The hook prompts the agent to use the built-in app tools to move only that active project into Working. It may take a short while, depending on the agent. If the project already appears there, no move is needed.

## Move a project down

Use the project's existing sidebar menu to “Remove from Working”, or ask Codex **“Move this project back to Projects”** / **“Move this project back to Pinned.”** An originally pinned project may return to Projects rather than Pinned when removed using the native menu. No project or chat is deleted. The plugin never automatically moves a completed project down.

## Limitations

- This is an advisory per-user-turn hook plus a skill, **not** a continuously running or instant native UI sorter. It depends on the agent having access to the Codex app tools.
- It cannot add custom buttons to native sidebar rows, change how many chats appear under a project, or guarantee active-first sorting within the native Pinned section. The Working custom section is the alternative.
- It only moves projects from Pinned or the default Projects section, leaving other custom sections and individual chats unchanged.
- No API key, external service, or background process is needed. The hook parses input locally without retaining it. The agent may spend a small amount of its ordinary usage on sidebar actions.

## 한국어

새 작업을 시작한 프로젝트를 상단 **작업 중** 섹션으로 올리고, 완료 후에도 사용자가 직접 내릴 때까지 유지합니다. 설치 후 Codex에서 훅을 검토·신뢰한 다음 “Project Active Sorter 설정해 줘. 작업 중 섹션을 맨 위에 만들어줘”라고 말하세요. 프로젝트 메뉴의 ‘작업 중에서 제거’를 이용하거나 “현재 프로젝트를 고정 영역으로 내려줘”라고 요청하면 됩니다. 실시간 네이티브 UI 확장이 아니라 작업 시작 시 지원되는 앱 도구를 실행하는 방식입니다.

## Uninstall

Disable the plugin in Codex, or run:

```sh
codex plugin remove project-active-sorter@active-project-tools
```

The Working section and its projects remain available. Move projects to a desired section or remove the custom section using Codex's existing UI. Removing the custom section does not delete projects or chats.

## Tests

```sh
python -m unittest discover -s tests
```

MIT license. Independent community plugin; not affiliated with or endorsed by OpenAI.
