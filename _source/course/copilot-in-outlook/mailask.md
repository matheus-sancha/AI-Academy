## TL;DR

Copilot in Outlook summarises a long thread in one click, with numbered citations that open the message
each point came from. Read it for what was decided, what is still open and who owes what. Check each
point against its citation, and read the last few messages yourself.

## Why it matters

Nobody wants to read twenty-three messages to find one decision. But a thread is a conversation that
changes its mind. The decision that holds is usually near the end, and a summary can weigh it the same
as everything before it.

## How it works

### Where you find it

<!-- verified tenant=2026-10 -->
Open the conversation and select **Summary by Copilot** (or **Summarize**) at the top of the thread.
Copilot scans the thread for key points and shows a summary above the messages. On a phone, open the
conversation and select the **Copilot** icon in the toolbar.
<!-- /verified -->

Microsoft says the summary can include *"numbered citations that, when selected, take you to the
corresponding email in the thread"*. A point without one is the summary's own wording.

### Attachments

<!-- verified tenant=2026-10 -->
For a PDF, PowerPoint or Word file attached to a message, select **Summarize a file**.
<!-- /verified -->

If the decision lives in an attachment, summarise the file, or better, open it ({{topic:wordask}}).

### Asking for what you need

The button gives Copilot's choice of key points. Read them for three things:

| Read for | Why |
|---|---|
| **What was decided** | What you'll act on. Check its citation and the last messages |
| **What is still open** | Questions nobody answered. A summary tends to drop them, because nobody repeated them |
| **Who owes what** | A wrong name is a commitment someone never made |

<!-- verified tenant=2026-10 -->
In the new Outlook for Windows and Outlook on the web, the **Copilot** icon in the navigation header
also opens a chat pane, where you can ask in your own words ({{topic:clarity}}).
<!-- /verified -->

<!-- verified tenant=2026-10 -->
Microsoft's pages don't say whether the chat pane reads the thread you have open, or how far back into
a long thread the summary reads.
<!-- /verified -->

## In practice at In Company

Three controlled documents are past their review date: `SOP70000114` *Engineering Change Notification
Process*, `SWI70000318` *Cladding Preparation and Inspection* and `TDS70000044`, a technical datasheet.
In Company's document controller's thread about them has run to twenty-three messages.

The summary reads well:

> *The owners agreed that all three documents will be re-reviewed by the end of the month. The SWI
> owner noted that revision C is in progress under ECN70000042. [1] [2]*

**Decided.** Citation [1] opens message 6, where the owners did agree to re-review all three. But in
message 21 the datasheet's owner proposes something else: `TDS70000044` describes a coating
In Company no longer buys, so it should be withdrawn, not reviewed. Message 22 agrees. The summary's
decision is out of date.

**Open.** Message 14 asked whether `SOP70000114` needs a full review or only a date change. Nobody
answered it, and the summary doesn't mention it.

**Who owes what.** Citation [2] checks out: revision C of `SWI70000318` is with its owner.

So the controller's note reads: SWI, revision C in progress; TDS, proposed for withdrawal; SOP, an open
question. The last three messages changed what the summary meant.

## Using it well

- **Read the summary for three things**: decided, open, who owes what.
- **Open the citation** behind any point you'll act on.
- **Read the last few messages yourself.**
- **Open the attachment** when the decision lives in a file.

## Prompts to try

<!-- unknown since=2026-12 -->
These prompts assume the chat pane answers from the thread you have open. If it seems not to, name
the thread's subject, *Documents past their review date*.
<!-- /unknown -->

**What was decided.** *Start from:* the thread, with the chat pane open.

```text
For each of SOP70000114, SWI70000318 and TDS70000044, what is the latest decision in this thread?
Cite the message it comes from.
```

*Check:* open each message it names, then read the last three.

**What is still open.** *Start from:* the same thread.

```text
List every question in this thread that nobody answered, with who asked it.
```

*Check:* message 14 should be listed.

**Before and after: a plain summary.** *Start from:* the same thread.

```text
Summarise this thread.
```

*What came back:* the re-review agreed in message 6, and nothing about the withdrawal proposed in
message 21. *Improved:*

```text
Summarise this thread in three parts: the most recent decisions, the questions still open, and who
owes what by when. Cite the message behind each point.
```

*Check:* each decision against the last messages, each name against its message.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| The summary's decision was later reversed | A summary weighs the whole thread, not the latest message | Read the last few messages before acting |
| An unanswered question is missing | Nobody repeated it, so it didn't look key | Ask what is still open, or skim for questions |
| A point you can't find in any message | No citation, or it was inferred | Open the citation; if there is none, don't rely on it |
| The decision is in the attachment, not the mail | The thread summary covers messages | Use **Summarize a file**, or open the file |

## Key terms

**Thread**: a conversation in Outlook, the original message and every reply to it.

**Citation**: a numbered link in a Copilot summary that opens the message a point came from.

**Reply-all thread**: a thread where everyone answers everyone, which is why it grows long and
changes direction.
