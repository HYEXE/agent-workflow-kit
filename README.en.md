# HYEXE Agent Workflow Kit

[한국어](README.md) · [Quick start](#quick-start) · [Reverse Prompting guide](plugins/reverse-prompting/README.en.md) · [Worked walkthrough](docs/reverse-prompting.en.md)

Open-source skills for writing prompts, building interfaces, and creating interactive presentations. Install the workflows you need and use them in your own agent environment.

**Start with Reverse Prompting** if you use Codex, Claude Code, or Antigravity. It helps you turn a goal or a reference output into a prompt you can paste into a new conversation. Install it from the public `main` branch. [From a useful example to a reusable prompt](docs/reverse-prompting.en.md)

[![Validation](https://github.com/HYEXE/agent-workflow-kit/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/HYEXE/agent-workflow-kit/actions/workflows/validate.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

| Plugin | Use it for | What it does |
| --- | --- | --- |
| **[Reverse Prompting](plugins/reverse-prompting/README.en.md)** | Writing a prompt from an interview, a target example, or feedback on past outputs | Produces a standalone prompt with observable checks. Available from the public `main` branch. |
| **Prompt Compiler** | Turning a request into completed work | Clarifies consequential gaps, executes and verifies. Separate skills help write or evaluate prompts. |
| **UI/UX Advisor** | Designing, auditing and implementing an existing UI | Uses a sourced knowledge base, compares tools against the existing stack, and supports accessible interactions and async states. |
| **Interactive Slides** | Explaining ideas through interaction | Creates browser presentations with adjustable variables, comparisons, quizzes and step-by-step demonstrations. |

These plugins bundle instructions and resources. Your agent's permissions and usage limits apply.

## Quick start

### Try Reverse Prompting in your agent

Follow the installation guide for Codex, Claude Code, Claude chat, Antigravity, or any agent that reads Agent Skills. Once the skill is available, paste this into your agent's chat. [Reverse Prompting installation guide](plugins/reverse-prompting/README.en.md)

```text
Use reverse-prompting to help me write a prompt for weekly team updates.
Ask one question at a time, then give me a prompt I can paste into a new chat.
```

### Install from the pinned Codex release

Use the stable tag below for Prompt Compiler, UI/UX Advisor, and Interactive Slides. For Reverse Prompting, use the public `main` installation instructions above.

Check that your Codex CLI supports `codex plugin` and that you're signed in.

```bash
codex plugin --help
codex login status
```

Register the marketplace at the published stable release `v0.1.2`. Check [Releases](https://github.com/HYEXE/agent-workflow-kit/releases) for newer tags.

```bash
codex plugin marketplace add HYEXE/agent-workflow-kit --ref codex-plugins-v0.1.2
```

Run the install commands for the plugins you want.

```bash
codex plugin add prompt-compiler@codex-plugins-kr
codex plugin add uiux-advisor@codex-plugins-kr
codex plugin add interactive-slides@codex-plugins-kr
```

Check `codex plugin list`, then open a new Codex task. Existing tasks may retain an older snapshot.

Try one of these in a **Codex** conversation.

```text
$prompt-compiler Improve the error messages in this repository's login form.
Keep the existing architecture, run the relevant tests, and reply in English.
```

```text
$uiux-advisor Read package.json and compare data-table tools for this project.
Consider overlap with installed packages, accessibility and adoption cost.
Reply in English.
```

```text
$create-interactive-slides Create a five-minute presentation in English
explaining Git commits, branches and merges to new developers.
Include an example the audience can manipulate in the browser.
```

The older plugins' instructions, reference material, and evaluations are primarily in Korean. The examples above show how to request English output.

## Scope and compatibility

- **Agents** — The current checkout provides four Codex plugins. Reverse Prompting also packages the same skill for Claude Code, Claude chat, and Antigravity. See its guide for what has been tested. [Reverse Prompting compatibility](plugins/reverse-prompting/README.en.md)
- **UI/UX** — Web standards and toolkit comparisons for React, Vue, Svelte, Angular, Solid and Astro. Verify implementation in the actual project and tool environment.
- **Presentations** — Outputs use HTML, CSS and JavaScript and run in a browser.
- **Platforms** — The validation workflow targets Ubuntu, Windows and macOS.
- **Versions** — The source tree and the pinned stable release can use different versions. [Source version table](README.md#포함-플러그인) · [Local marketplace setup](docs/plugin-updates.md#로컬-marketplace-업데이트)

## Verification

From a checkout, run the deterministic checks with Python's standard library. CI uses Python 3.13.

```bash
python3 scripts/validate_all.py
python3 -m unittest discover -s tests -p "test_*.py"
```

Stored observations record historical behavior under the model and environment used for each observation. Live model evaluation is a separate workflow that records model, CLI, plugin and dataset provenance. Browser behavior must also be checked separately from static deck validation.

[Release policy](docs/releases.md)

## Contribute

Share a reproducible use case, an installation obstacle, or a difference you observe when using English. English issue descriptions are welcome. Exclude credentials and private task data. [Open an issue](https://github.com/HYEXE/agent-workflow-kit/issues/new/choose)

[Contributing](CONTRIBUTING.md) · [Updates](docs/plugin-updates.md) · [Roadmap](ROADMAP.md) · [Security](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md)

If this helps your work, give it a Star and share what you built.

HYEXE maintains this independent open-source project. Original code and content use Apache-2.0. [License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
