# From a useful example to a reusable prompt

You have a weekly support summary that helps your team decide which issues to investigate. Next week, you want an agent to produce the same kind of summary from a new set of tickets. Writing “summarize these tickets like last time” leaves a fresh chat guessing what mattered about the earlier result.

Reverse Prompting helps turn those decisions into a prompt you can reuse. It works from a goal, an example, or feedback on earlier outputs. The walkthrough below uses a fictional support queue so you can try it with your own material.

## Start with the decision the output should support

If your goal is still broad, let the agent interview you. One well-chosen question can change the shape of the work.

```text
Use reverse-prompting to help me write a prompt for weekly support summaries.
Ask one question at a time. Give me a standalone prompt when you have enough context.
```

An opening question might be “Who reads the summary, and what decision should it help them make?” If support leads use it to decide which issues deserve investigation, the prompt should surface recurring issues, the available evidence, and a next step. If the audience or decision changes, so should the output.

## Show which parts of the example should carry over

If you already have a good result, give the agent the example and say what you want it to preserve.

```text
Use reverse-prompting to make a reusable prompt from this weekly support summary.
Keep the headings and the level of detail. Treat the topic and figures as sample data.
Use only the tickets supplied each week, and anonymize customer identifiers.

Issue — CSV exports stalled for large reports.
Evidence — Three of the twelve tickets mentioned exports above 50,000 rows.
Next step — Check the export logs for the affected reports.
```

The example shows a three-part structure and a count tied to the supplied tickets. It leaves the priority threshold and maximum number of issues open. For a draft, the prompt can use one entry per recurring issue and ask for counts only when the input supports them.

## Try the result in a fresh chat

A candidate prompt might look like this.

```text
Create a weekly support summary for the support lead who decides which issues to investigate.
Use the ticket notes below. Write one entry per recurring issue and use these three lines in each entry.

Issue — Describe the observed symptom in one sentence.
Evidence — Give the number of supplied tickets that support it when a count is available. State when a count is unavailable.
Next step — Suggest one concrete check the team can perform to investigate.

Use the ticket notes as source material. Replace customer names and identifiers with consistent anonymous labels. Keep claims scoped to the supplied tickets. If the notes do not establish a recurring issue, say so.

Ticket notes
[Paste this week's ticket notes here]
```

Test the prompt with a different batch of tickets. Check that the headings survive, each count matches the input, and customer details stay anonymous. If a useful detail disappears or an unsupported claim appears, give the skill the new result and your correction. Ask it to revise the relevant instruction while carrying forward the decisions you already made.

Use the installation guide to try the same workflow in Codex, Claude Code, Claude chat, or Antigravity. [Reverse Prompting setup and examples](../plugins/reverse-prompting/README.en.md)
