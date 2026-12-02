# HYEXE Agent Workflow Kit

Open-source agent skills for writing prompts, building interfaces, and creating interactive presentations.

[한국어](README.md) · [Quick start](#quick-start)

## Plugins

| Plugin | Source version | Use it to |
| --- | --- | --- |
| `reverse-prompting` | `0.1.0` | Turn a goal or sample output into a reusable prompt |
| `prompt-compiler` | `0.7.2` | Clarify a request, carry it out, and verify the result. [Guide](plugins/prompt-compiler/README.md) |
| `uiux-advisor` | `0.11.0` | Design and review interfaces, and compare implementation tools. [Skill](plugins/uiux-advisor/skills/uiux-advisor/SKILL.md) |
| `interactive-slides` | `0.7.1` | Create presentations people can interact with in a browser. [Skill](plugins/interactive-slides/skills/create-interactive-slides/SKILL.md) |

## Quick start

Install **Reverse Prompting** in Codex from the public `main` branch.

```sh
codex plugin marketplace add HYEXE/agent-workflow-kit --ref main
codex plugin add reverse-prompting@codex-plugins-kr
```

In a new conversation, try `$reverse-prompting Ask me one question at a time, then write a reusable prompt for my weekly reports.` [Install in Claude Code, Claude, or Antigravity](plugins/reverse-prompting/README.en.md) · [Worked example](docs/reverse-prompting.en.md)

For pinned versions of the **other Codex plugins**, register the stable channel and run the install commands you need.

```sh
codex plugin marketplace add HYEXE/agent-workflow-kit --ref codex-plugins-v0.1.2
codex plugin add prompt-compiler@codex-plugins-kr
codex plugin add uiux-advisor@codex-plugins-kr
codex plugin add interactive-slides@codex-plugins-kr
```

If you already have `codex-plugins-kr` registered, see [how to switch channels or update](docs/plugin-updates.md).

## Project docs

[Releases](https://github.com/HYEXE/agent-workflow-kit/releases) · [Release policy](docs/releases.md) · [Contributing and tests](CONTRIBUTING.md) · [Security](SECURITY.md) · [Apache-2.0](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
