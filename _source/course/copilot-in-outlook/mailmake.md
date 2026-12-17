## TL;DR

Copilot in Outlook can draft a message from a few words, and coach a message you wrote, on
tone, clarity and how the reader is likely to take it. Coaching is the safer habit: your
facts and commitments stay yours, and only how they land changes. Whichever you use, read the
whole message before you send it.

## Why it matters

A drafted email is fluent and polite, which is why it gets sent unread. Once it's sent, any date or
promise in it is yours. The facts should come from you, not from what a model thinks is likely
({{topic:llm}}).

## How it works

### Drafting

<!-- verified tenant=2026-10 -->
Start a new message, select the **Copilot** icon in the toolbar, then **Draft** (in classic Outlook,
**Draft with Copilot**). Type what you want and select **Generate**. You can change the length or tone,
try again, or give a new prompt. When you're happy, select **Keep it**, then edit and send. Replying
works the same way, from **Help me write** or **Help me reply**. Drafting doesn't work on messages
written in plain text, only HTML.
<!-- /verified -->

Microsoft notes that when you keep a draft, the message's sensitivity label may rise if the
generated content carries a higher one. Check the label before you send.

### Coaching

<!-- verified tenant=2026-10 -->
Write the message yourself, select the **Copilot** icon, then **Coaching by Copilot**. Copilot comments on
**tone**, **clarity** and **reader sentiment**. You can work suggestions in by hand, or select **Apply
all suggestions**.
<!-- /verified -->

**Apply all suggestions** regenerates your text, with the risk of any rewrite: a date softened, a
condition dropped.

### Which to use

| You start from | What fills the message | Typical failure |
|---|---|---|
| A few words to Copilot | Copilot's sense of what such a message says | Invented specifics: dates, offers, promises |
| Your own draft, coached | Your facts, Copilot's suggestions on how they land | A qualifier lost if you *Apply all* without reading |
| Your own draft, sent as written | Your facts and your tone | Only what you'd risk without Copilot |

As in Word ({{topic:wordmake}}), the more of the content is yours, the less Copilot can invent.

## In practice at In Company

With the thread summarised ({{topic:mailask}}), In Company's document controller writes to the three
owners.

**The quick draft.** *"Remind the owners of SOP70000114, SWI70000318 and TDS70000044 that their review
is overdue."* The draft is courteous. It also asks all three owners to *"complete the review
by the end of the month"*. That was already out of date: the datasheet is proposed for withdrawal, not
review. And it closes: *"If you need more time, a 30-day extension can be arranged."* Nobody offered
that, and the controller can't grant it. Discard it.

**Your facts, coached.** The controller writes three short paragraphs, one per document:

- `SOP70000114`: please confirm whether this needs a full review or only a new review date, by Friday.
- `SWI70000318`: no action until revision C is released under `ECN70000042`; the review is then
  complete.
- `TDS70000044`: please confirm the withdrawal you proposed, so it can be made obsolete.

**Coaching by Copilot** says the opening reads as blunt, and suggests saying why the dates matter.
Fair: the controller works that in by hand.

**Apply all, read once.** Trying **Apply all suggestions** on a copy, the controller finds
*"by Friday"* has become *"at your earliest convenience"*. That's softer, and means nobody has to
answer. The controller keeps the hand-edited version.

## Using it well

- **Write the facts yourself**: document numbers, dates, asks.
- **Use coaching for how it lands**, not for what it says.
- **Read what *Apply all suggestions* changed**: dates, names, conditions.
- **Never send a commitment you didn't write**: an extension, an approval, a date.
- **Read the whole message before you send it**, and check its sensitivity label.

## Prompts to try

**Before and after: a reminder.** *Start from:* a new message, **Draft**.

```text
Remind the owners their reviews are overdue.
```

*What came back:* a polite reminder with a wrong deadline and an extension nobody offered. *Improved:*

```text
One short paragraph per document. SOP70000114: ask the owner to confirm by Friday whether it needs a
full review or only a new review date. SWI70000318: no action until revision C is released under
ECN70000042. TDS70000044: ask the owner to confirm the withdrawal they proposed. Offer nothing else.
```

*Check:* every date and ask as you wrote it, and nothing added.

**A reply.** *Start from:* purchasing's message 4 in the thread, **Help me reply**.

```text
Thank purchasing for the warning about TDS70000044. Say we will tell them before it is withdrawn,
and ask who updates the cladding supplier's purchase specification. Don't promise a date.
```

*Check:* no date or promise you didn't write.

**Change the tone, keep the facts.** *Start from:* a draft you generated, before **Keep it**.

```text
Make this warmer, but keep every date, document number and ask exactly as written.
```

*Check:* compare with the previous version; *"by Friday"* must survive.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| The draft offers something you can't give | Nothing told it the facts, so it wrote what is likely | Discard; write the facts yourself, then coach |
| *"By Friday"* became *"at your earliest convenience"* | *Apply all suggestions* regenerated the text | Work suggestions in by hand, or restore the date |
| **Draft** isn't offered | The message is in plain text | Switch the message to HTML |
| The sensitivity label changed | Generated content can raise it | Check the label before you send |

## Key terms

**Draft with Copilot**: Copilot writes a message from your prompt, which you keep, adjust or discard.

**Coaching by Copilot**: Copilot comments on a message you wrote, on tone, clarity and reader sentiment.

**Sensitivity label**: a marking on a message or file that says how confidential it is.
