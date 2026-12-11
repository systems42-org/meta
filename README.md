# Requirements Wiki — Starter

You bring the raw material; the AI agent files it.

## The pattern

This wiki follows the Karpathy three-layer LLM-wiki pattern, and everything it
adds to your repository sits in one folder, `sys42/`. `sys42/spec/raw/` holds
your immutable sources — interview notes, transcripts, specs — which you drop
in and never edit. `sys42/spec/wiki/` holds the structured, interlinked
requirements knowledge (domain terms, stakeholders, use cases, stories, and
more) that the AI agent reads sources into and keeps current. The method in
`sys42/method/` — the schema `AGENTS.md`, templates, anchors, metamodel —
defines the content types and conventions both layers share, and evolves with
you over time. Your own additions to it go into `sys42/custom/`.

"Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase"
([Karpathy, *LLM Wiki*](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)). The agent writes the wiki; you read, navigate
and graph it in Obsidian. Obsidian is recommended, not required: the wiki stays
plain Markdown, and `./sys42/dashboard.sh` shows it to readers without Obsidian.

## Quick start

1. Run `./sys42/dashboard.sh` to start the live dashboard (Docker) at
   `http://localhost:8080` — a browsable view of the wiki, useful even while it's
   still empty. It runs the release that `dashboard_version:` in
   `sys42/sys42.yaml` names. `./sys42/dashboard.sh update` names the newest.
2. Open the `sys42/` folder in Obsidian (**Open folder as vault**) to navigate
   and graph-view the wiki directly.
3. Point your agentic harness at the repository root. It reads `AGENTS.md`,
   whose Systems42 block leads to `sys42/method/AGENTS.md`, and finds the
   bundled skills in `.agents/skills/` (OpenCode, Codex, Copilot); Claude Code
   reads them through `CLAUDE.md` and the links in `.claude/skills/`.
4. Need a second wiki for another system? Run
   `sys42/method/scripts/new-project.sh new ../foo --name "Foo"` in the
   Systems42 meta repository (or ask the agent: "start a new project"). It
   creates one beside that folder with the method files and none of the
   content, and an empty `sys42/spec/wiki/decisions/`: decisions are content,
   not method. `new-project.sh sync ../foo` later pushes method fixes into it,
   never content. Method work done *in* the project — new content types,
   templates, kept in `method:` commits — comes back with `new-project.sh
   harvest ../foo`: a patch to review and apply here, plus the list of new
   `sys42/spec/wiki/` folders to bring over. See
   [`sys42/method/docs/GETTING-STARTED.md`](sys42/method/docs/GETTING-STARTED.md).

What changed recently: [`sys42/method/CHANGELOG.md`](sys42/method/CHANGELOG.md).
