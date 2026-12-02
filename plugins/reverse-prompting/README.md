# Reverse Prompting

[English guide](README.en.md) · [English walkthrough](../../docs/reverse-prompting.en.md)

목표나 마음에 드는 결과물에서 출발해, 다른 대화에 그대로 붙여 넣을 수 있는 프롬프트를 만듭니다. Codex, Claude Code, Antigravity가 하나의 [Agent Skill](skills/reverse-prompting/SKILL.md)을 사용합니다.

- **목표에서 시작** — 결과를 바꿀 질문을 한 번에 하나씩 답하면 대상, 결과물, 제약 조건과 완료 기준이 담긴 프롬프트를 받습니다.
- **예시에서 시작** — 문서, 코드, 화면, 이전 답변 등 원하는 결과를 제공하면, 관찰할 수 있는 특징과 추정이 필요한 부분을 구분해 재사용 가능한 프롬프트를 받습니다.

완성된 프롬프트는 독립된 결과물로 제공됩니다. 남은 가정이나 결정 사항은 필요한 경우 프롬프트와 함께 전달합니다. 프롬프트를 실행하려면 별도로 요청하세요.

## 로컬 체크아웃에서 설치

이 플러그인이 들어 있는 체크아웃의 저장소 루트에서 사용할 호스트 하나를 선택하세요.

### Codex

```sh
codex plugin marketplace add /absolute/path/to/agent-workflow-kit
codex plugin add reverse-prompting@codex-plugins-kr
```

새 대화에서 `$reverse-prompting`을 입력합니다. 같은 이름의 marketplace를 이미 등록했다면 현재 체크아웃을 가리키는지 확인하세요. [로컬 marketplace 업데이트](../../docs/plugin-updates.md#로컬-marketplace-업데이트)

### Claude Code

```sh
claude --plugin-dir ./plugins/reverse-prompting
```

열린 Claude Code 세션에서 `/reverse-prompting:reverse-prompting`을 입력합니다. 이 명령으로 시작한 세션에서 플러그인을 사용할 수 있습니다. [Claude Code 플러그인 문서](https://code.claude.com/docs/en/plugins/create#develop-without-a-marketplace)

### Antigravity

```sh
agy plugin install ./plugins/reverse-prompting
```

Antigravity 채팅에서 `/reverse-prompting`을 선택하거나 `reverse-prompting 스킬을 사용해줘`라고 요청합니다. CLI의 입력 목록에 `/reverse-prompting:reverse-prompting`이 표시되면 그 이름으로 실행하세요. App이나 IDE에서 직접 설치하려면 작업공간의 `.agents/plugins/` 아래에 `plugins/reverse-prompting/` 폴더 전체를 복사합니다. [Antigravity 플러그인 문서](https://antigravity.google/docs/plugins) · [agent-skills의 Antigravity 설치 예시](https://github.com/addyosmani/agent-skills/blob/main/docs/antigravity-setup.md)

### Claude 채팅과 다른 에이전트

Claude 채팅이나 Claude Desktop에서는 스킬 폴더를 ZIP으로 만들어 **Customize → Skills → + → Create skill → Upload a skill**로 추가하세요. 아래 명령은 저장소 루트에서 실행합니다. [Claude 커스텀 스킬 문서](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

```sh
(cd plugins/reverse-prompting/skills && python3 -m zipfile -c ../reverse-prompting.zip reverse-prompting)
```

ZIP은 `plugins/reverse-prompting/reverse-prompting.zip`에 생깁니다. 파일 안의 최상위 폴더는 `reverse-prompting/`입니다. [Claude 스킬 패키징 문서](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

Agent Skills 호환 에이전트에는 `plugins/reverse-prompting/skills/reverse-prompting/` 폴더 전체를 호스트의 스킬 경로에 복사하세요. 프로젝트별 설치 경로는 Codex와 Antigravity가 `.agents/skills/`, Claude Code가 `.claude/skills/`입니다. [Agent Skills 명세](https://agentskills.io/specification) · [Codex Skills](https://developers.openai.com/codex/skills/) · [Claude Code Skills](https://code.claude.com/docs/en/skills) · [Antigravity Skills](https://antigravity.google/docs/skills)

`skills` CLI를 사용한다면 설치 대상 프로젝트에서 체크아웃의 절대 경로를 지정하고 호스트를 선택하세요. [skills CLI 설치 문서](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)

```sh
npx skills add /absolute/path/to/agent-workflow-kit/plugins/reverse-prompting --skill reverse-prompting
```

### 로컬 패키지 검사

각 CLI가 설치되어 있으면 저장소 루트에서 해당 패키지를 검사할 수 있습니다. [Claude Code 검증 문서](https://code.claude.com/docs/en/plugins/create#test-and-debug) · [Antigravity 검증 문서](https://antigravity.google/docs/build-plugins)

```sh
claude plugin validate ./plugins/reverse-prompting
agy plugin validate ./plugins/reverse-prompting
```

## 공개 소스에서 설치

`HYEXE/agent-workflow-kit`의 공개 `main`에서 설치합니다. Codex와 Claude Code에서 각 호스트의 marketplace를 등록할 수 있습니다. [Codex 플러그인 문서](https://developers.openai.com/plugins/build/plugins) · [Claude Code marketplace 문서](https://code.claude.com/docs/en/plugins/marketplace-reference)

```sh
# Codex CLI
codex plugin marketplace add HYEXE/agent-workflow-kit --ref main
codex plugin add reverse-prompting@codex-plugins-kr

# Claude Code CLI
claude plugin marketplace add https://github.com/HYEXE/agent-workflow-kit.git
claude plugin install reverse-prompting@hyexe-agent-workflow-kit
```

Codex에 `codex-plugins-kr`가 이미 등록되어 있다면 현재 ref를 확인하세요. `main`에서 업데이트하려면 marketplace를 갱신하세요. stable 태그에서 `main`으로 전환하는 절차도 안내에 나와 있습니다. [플러그인 업데이트 안내](../../docs/plugin-updates.md)

다른 에이전트에는 `skills` CLI로 이 스킬만 설치할 수 있습니다. 설치할 프로젝트에서 실행하고 호스트를 선택하세요. [skills CLI 설치 문서](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)

```sh
npx skills add https://github.com/HYEXE/agent-workflow-kit/tree/main/plugins/reverse-prompting/skills/reverse-prompting --skill reverse-prompting
```

## 사용 예시

```text
reverse-prompting 스킬을 사용해줘. 팀의 주간 고객 피드백을 요약하는
프롬프트를 만들고 싶어. 결과를 바꿀 질문부터 하나씩 물어봐.
```

```text
reverse-prompting 스킬을 사용해줘. 첨부한 두 요약의 형식과 길이를
재현할 수 있는 프롬프트를 만들어줘. 예시에 나온 고객 이름은 일반화해줘.
```

## 참고 및 라이선스

Agent Skill 구성과 배포 방식은 Addy Osmani의 프로젝트를 참고했습니다. 한 질문씩 의도를 확인하는 방식은 `interview-me`에서 영감을 받았습니다. [agent-skills](https://github.com/addyosmani/agent-skills) · [interview-me](https://github.com/addyosmani/agent-skills/tree/main/skills/interview-me)

스킬 폴더에는 Apache-2.0 라이선스가 포함되어 있습니다. [LICENSE](skills/reverse-prompting/LICENSE)
