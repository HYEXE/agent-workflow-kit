# HYEXE Agent Workflow Kit

프롬프트 작성, UI 구현, 인터랙티브 발표 제작을 위한 오픈소스 에이전트 스킬 모음입니다.

[English](README.en.md) · [빠른 시작](#빠른-시작)

## 포함 플러그인

| 플러그인 | 소스 버전 | 용도 |
| --- | --- | --- |
| `reverse-prompting` | `0.1.0` | 목표나 결과 예시를 재사용할 프롬프트로 정리 |
| `prompt-compiler` | `0.7.2` | 요청을 구체화하고 작업을 실행·검증. [가이드](plugins/prompt-compiler/README.md) |
| `uiux-advisor` | `0.11.0` | UI를 설계·검토하고 구현에 쓸 도구를 비교. [스킬](plugins/uiux-advisor/skills/uiux-advisor/SKILL.md) |
| `interactive-slides` | `0.7.1` | 브라우저에서 조작할 수 있는 발표 제작. [스킬](plugins/interactive-slides/skills/create-interactive-slides/SKILL.md) |

## 빠른 시작

**Reverse Prompting**을 Codex에 설치하려면 공개 `main`을 사용하세요.

```sh
codex plugin marketplace add HYEXE/agent-workflow-kit --ref main
codex plugin add reverse-prompting@codex-plugins-kr
```

새 대화에서 `$reverse-prompting 주간 보고서용 프롬프트를 만들 수 있도록 한 번에 질문 하나씩 해줘.`라고 요청해 보세요. [Claude Code·Claude·Antigravity 설치](plugins/reverse-prompting/README.md) · [영문 실전 예제](docs/reverse-prompting.en.md)

**기존 Codex 플러그인**의 고정 버전을 설치하려면 stable 채널을 사용하세요. 등록 후 필요한 플러그인만 추가하면 됩니다.

```sh
codex plugin marketplace add HYEXE/agent-workflow-kit --ref codex-plugins-v0.1.2
codex plugin add prompt-compiler@codex-plugins-kr
codex plugin add uiux-advisor@codex-plugins-kr
codex plugin add interactive-slides@codex-plugins-kr
```

이미 `codex-plugins-kr`을 등록했다면 [채널 전환 및 업데이트](docs/plugin-updates.md)를 확인하세요.

## 프로젝트 문서

[릴리스](https://github.com/HYEXE/agent-workflow-kit/releases) · [릴리스 정책](docs/releases.md) · [기여 및 검증](CONTRIBUTING.md) · [보안](SECURITY.md) · [Apache-2.0](LICENSE) · [제3자 고지](THIRD_PARTY_NOTICES.md)
