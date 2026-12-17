## TL;DR

Mail has two traps. A summary flattens a thread, so a caveat raised once and never answered can
disappear. And a fluent drafted reply gets sent unread, with a wrong commitment and your name
on it. Copilot's reach also ends at your own
mailbox: shared, archive and group mailboxes, and some encrypted mail, are out of its sight.

## Why it matters

Microsoft says it directly: *"Review, edit, and verify anything it creates for you."* Its privacy page
adds that generated responses *"aren't guaranteed to be 100% factual"*. In
mail, that review is the last step before something reaches another person.

## How it works

### A summary keeps what was repeated

A summary picks the key points of a thread ({{topic:mailask}}). What makes a point look key is that
people return to it. A warning raised once, in message 4, and never answered, looks like noise. Yet
it may matter most. You can't ask Copilot to find what it didn't think
mattered. Before a reply that commits anyone to anything, skim the thread for conditions, warnings
and unanswered questions.

### A draft sounds finished

A generated draft has no rough edges to make you stop and read it. The fix is the habit from
{{topic:mailmake}}: write the facts yourself, and read every message in full before you send it.

### What Copilot can't reach

<!-- verified tenant=2026-10 -->
Microsoft's FAQ: Copilot's features are *"only available on a user's primary mailbox. They are not
available on a user's archive mailbox, group mailboxes, or shared and delegate mailboxes."* Copilot
also can't read mail encrypted with **S/MIME** or **Double Key Encryption**. The chat pane needs a work
account and the new Outlook for Windows or Outlook on the web.
<!-- /verified -->

For other protected mail, Copilot honours the rights you hold. It only sees what you could
already open ({{topic:visibility}}). Microsoft also says prompts, responses and the data Copilot reads
*"aren't used to train foundation LLMs"*.

### Smaller limits

- **Language.** Many languages are supported. Prioritising mail supports fewer (Microsoft's *Tier 1*
  languages).
- **Meeting preparation.** When little has been shared about a meeting, Microsoft says the result can
  be generic.

<!-- verified tenant=2026-10 -->
Microsoft doesn't say how far back Copilot reaches into an old thread in your primary mailbox, or
whether it reads attachment types beyond PDF, Word and PowerPoint.
<!-- /verified -->

## In practice at In Company

The document controller closes out the three overdue documents.

**The caveat that went missing.** The datasheet's owner has confirmed the withdrawal of `TDS70000044`
({{topic:mailtriage}}). Before sending the reply that makes it obsolete, the
controller skims the thread for conditions and finds message 4, from purchasing: *"TDS70000044 is cited
in our cladding supplier's purchase specification. Please tell us before it's withdrawn."* Nobody
answered it, and neither the summary nor the reply included it. The controller adds
purchasing to the reply and asks them to update the specification first. Sent as
drafted, the reply would have left the supplier citing a withdrawn datasheet.

**The mailbox Copilot can't see.** Owners' questions about reviews also arrive in the In Company shared
*Document Control* mailbox. There's no summary button there: Copilot works only on the primary mailbox.
The thread is short, so the controller reads it.

**The reply, read once.** The controller reads the final message top to bottom, checks the three
document numbers against the thread, and sends it.

## Using it well

- **Skim the thread for warnings and unanswered questions** before any reply that commits someone.
- **Read every draft in full** before sending it.
- **Know where Copilot can't help**: shared, delegate, group and archive mailboxes, and S/MIME or
  Double Key encrypted mail.
- **Expect weaker results** in languages Microsoft supports less well.

## Prompts to try

**Before and after: the lost caveat.** *Start from:* the owner's *"Confirmed, withdraw"* reply,
**Help me reply**.

```text
Reply confirming that TDS70000044 will be withdrawn.
```

*What came back:* a tidy reply that never mentions purchasing. *Improved:*

```text
Reply confirming that TDS70000044 will be withdrawn once purchasing has updated the cladding
supplier's purchase specification. Ask purchasing to confirm when that is done.
```

*Check:* add purchasing to the recipients yourself, and read the reply in full.

**A shared mailbox.** *Start from:* a thread from the *Document Control* mailbox, pasted into
Copilot Chat ({{topic:m365chat}}).

```text
Below is a mail thread. List each question an owner asks, with the message it is in. Don't answer
them.
```

*Check:* skim the thread and count the questions yourself.

**The last read.** *Start from:* your final message, pasted into Copilot Chat.

```text
List every date, commitment, name and document number in the message below, one per line.
```

*Check:* each line against the thread, then read the message once more.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| A warning from early in the thread is missing | Raised once and unanswered, so not a key point | Skim for conditions and questions before replying |
| A wrong commitment went out | A fluent draft was sent unread | Read every message in full before sending |
| No Copilot in a shared mailbox | Copilot works only on your primary mailbox | Read it yourself |
| *"Can't summarise"* on an encrypted message | S/MIME and Double Key Encryption are out of reach | Read the message yourself |
| A generic meeting brief | Little was shared about the meeting | Add the documents yourself, or prepare without it |

## Key terms

**Primary mailbox**: your own mailbox, the one Outlook opens with your account. Shared, delegate,
group and archive mailboxes are separate.

**Shared mailbox**: one mailbox that several people read and send from, such as a team address.

**S/MIME, Double Key Encryption**: two ways of encrypting mail so that Copilot can't read it.
