# Worked examples

## Goal interview

**User request** — “고객 지원 문의를 정리하는 프롬프트가 필요해. 질문은 한 번에 하나씩 해줘.”

**First question** — “문의 정리 결과를 보고 누가 어떤 결정을 내리나요? 담당자가 다음 답변을 준비할 때 쓰는 경우와 리더가 반복 이슈를 찾는 경우에 필요한 출력이 달라집니다.”

**User answer** — “지원 담당자가 다음 답변을 준비할 때 쓸 거야. 사실, 미확인 정보, 다음 확인 질문만 뽑아줘.”

The goal, audience, and deliverable are clear. Return a prompt that takes a ticket as input, produces those three fields, and grounds each fact in the ticket. Derive a check for empty sections and unsupported claims only if those details matter to the user's task.

## Prompt from an example and corrections

**User request** — “아래 예시와 비슷한 배포 요약을 만드는 프롬프트를 작성해줘. 예시의 실제 서비스명은 재사용하지 마.”

**Example** — “영향: 검색 지연. 조치: 캐시 설정 복원. 다음 확인: 11:30에 오류율과 p95 재확인.”

**Observed** — The example uses three short fields in a fixed order. The last field names a time and observable checks. The user asked to omit the example service name.

**Inferred** — A timestamp is useful when supplied. The example alone does not establish a timezone, SLA threshold, or default check time.

**Candidate prompt**

> Summarize the incident notes in Korean for the engineer taking over. Use three lines in this order.
>
> - **영향** — State the observed user-facing impact.
> - **조치** — State the action already taken.
> - **다음 확인** — State the scheduled time and concrete metrics to check. If the time is absent, write “시간 미정”.
>
> Use only details supported by the notes. Preserve exact metric names and values. Replace service identifiers with neutral labels. Before returning, check that all three lines are present and that every value is supported by the input.
>
> Incident notes
> `[PASTE INCIDENT NOTES]`

If the user later says the check time must remain blank when unknown, change that rule and leave the confirmed output structure intact.

## General prompt structure

Use only the sections the task needs.

- **Outcome** — What the next agent should deliver and who will use it.
- **Inputs** — New-chat-safe references to provided data or explicit placeholders.
- **Constraints** — Fixed decisions, material limits, and permission boundaries.
- **Deliverable** — Format, language, and required content.
- **Checks** — Observable criteria for accepting the result and a rule for missing required input.
