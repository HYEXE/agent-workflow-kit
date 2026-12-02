# Reverse Prompting

[한국어](README.md) · [Worked walkthrough](../../docs/reverse-prompting.en.md) · [HYEXE Agent Workflow Kit](../../README.en.md)

Turn a rough goal, an example, or feedback on a previous answer into a prompt you can paste into a fresh conversation. Reverse Prompting is a single Agent Skill packaged for Codex, Claude Code, and Antigravity. [Skill instructions](skills/reverse-prompting/SKILL.md)

- **Start from a goal.** Answer one question at a time about the decisions that would change the output. The skill drafts when the deliverable, important constraints, and acceptance checks are clear enough.
- **Start from an example.** Supply a sample report, screenshot, or previous answer. The skill identifies which features to preserve, applies your corrections, and flags consequential assumptions. It returns a candidate prompt that targets the observed result.

You get a standalone prompt with the inputs, format, constraints, and checks the next agent needs. The workflow ends with the prompt. To run the task as well, ask separately.

## Install from a checkout

Start in the root of a checkout containing this plugin and choose one installation path.

### Codex

```sh
codex plugin marketplace add "$PWD"
codex plugin add reverse-prompting@codex-plugins-kr
```

Open a new Codex conversation and enter `$reverse-prompting`. If `codex-plugins-kr` is already registered, check that it points to this checkout. [Codex plugin documentation](https://developers.openai.com/plugins/build/plugins)

### Claude Code

```sh
claude --plugin-dir ./plugins/reverse-prompting
```

Enter `/reverse-prompting:reverse-prompting` in the session started by this command. [Claude Code plugin documentation](https://code.claude.com/docs/en/plugins/create#develop-without-a-marketplace)

### Antigravity

```sh
agy plugin install ./plugins/reverse-prompting
```

Select the skill in chat or ask Antigravity to use `reverse-prompting`. If the CLI shows `/reverse-prompting:reverse-prompting`, use that command. For a project-local install in the app or IDE, copy the whole `plugins/reverse-prompting/` directory into `.agents/plugins/` in your workspace. [Antigravity plugin documentation](https://antigravity.google/docs/plugins)

### Claude chat and Claude Desktop

Create an upload ZIP from the repository root. Use `python` in place of `python3` if that is your Python command.

```sh
cd plugins/reverse-prompting/skills
python3 -m zipfile -c ../reverse-prompting.zip reverse-prompting
```

Upload `plugins/reverse-prompting/reverse-prompting.zip` from **Customize → Skills → + → Create skill → Upload a skill**. The archive has `reverse-prompting/` as its top-level folder. Ask Claude to use the skill by name in a new chat. [Claude skill settings](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Custom skill packaging](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

### Other Agent Skills hosts

Copy the whole `plugins/reverse-prompting/skills/reverse-prompting/` folder into your host's skill directory. Keep `SKILL.md` and its companion files together. For project-level skill installs, Codex and Antigravity use `.agents/skills/`, and Claude Code uses `.claude/skills/`. [Agent Skills specification](https://agentskills.io/specification) · [Codex Skills](https://developers.openai.com/codex/skills/) · [Claude Code Skills](https://code.claude.com/docs/en/skills) · [Antigravity Skills](https://antigravity.google/docs/skills)

If you use the `skills` CLI, run the following from the project where you want the skill, then select your agent. [skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)

```sh
npx skills add /absolute/path/to/agent-workflow-kit/plugins/reverse-prompting --skill reverse-prompting
```

## Install from GitHub

Install from the public `main` branch of `HYEXE/agent-workflow-kit`.

```sh
# Codex
codex plugin marketplace add HYEXE/agent-workflow-kit --ref main
codex plugin add reverse-prompting@codex-plugins-kr

# Claude Code
claude plugin marketplace add https://github.com/HYEXE/agent-workflow-kit.git
claude plugin install reverse-prompting@hyexe-agent-workflow-kit
```

If Codex already has `codex-plugins-kr` registered, check its ref first. Upgrade a registration that already follows `main`, or follow the update guide to switch from a pinned stable tag to `main`. [Marketplace update guide](../../docs/plugin-updates.md)

For other Agent Skills hosts, select your agent when the installer prompts you.

```sh
npx skills add https://github.com/HYEXE/agent-workflow-kit/tree/main/plugins/reverse-prompting/skills/reverse-prompting --skill reverse-prompting
```

## Try it

Paste a request into the agent's chat after loading the skill.

```text
Use reverse-prompting to help me write a prompt for our weekly customer feedback
summary. Ask one question at a time, then give me a prompt I can reuse next week.
```

```text
Use reverse-prompting to turn the two attached reports into a prompt for future
reports. Preserve the section order and level of detail. Use placeholders for
names, dates, and numbers that change from week to week.
```

See how an interview and a sample output become prompts you can reuse. [Worked walkthrough](../../docs/reverse-prompting.en.md)

## Verification

Local checkout installation was verified in Codex and Claude Code. The Antigravity manifest passed its published schema validation. The Claude upload bundle was checked for ZIP integrity and the required directory layout. Antigravity runtime and Claude chat upload remain unverified.

With the corresponding CLI installed, run the package check from the repository root. [Claude Code validation](https://code.claude.com/docs/en/plugins/create#test-and-debug) · [Antigravity validation](https://antigravity.google/docs/build-plugins)

```sh
claude plugin validate ./plugins/reverse-prompting
agy plugin validate ./plugins/reverse-prompting
```

## Credits and license

Addy Osmani's `agent-skills` informed the package layout. Its `interview-me` skill inspired the one-question-at-a-time workflow. [agent-skills](https://github.com/addyosmani/agent-skills) · [interview-me](https://github.com/addyosmani/agent-skills/tree/main/skills/interview-me)

The skill directory includes the Apache 2.0 license. [License](skills/reverse-prompting/LICENSE)
