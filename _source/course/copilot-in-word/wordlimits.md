## TL;DR

Copilot in Word gets thin in specific places. There's a limit to how
much it processes per prompt, so long documents lose detail. Its quality is highest in English. It
works with words, so meaning carried only by formatting can fall out. Microsoft doesn't say how it
treats tracked changes, comments or embedded objects. And it can't judge whether anything is true.

## Why it matters

These failures don't announce themselves. A summary reads just as smoothly when it has skipped the
last third. A rewrite that loses a red **HOLD POINT** looks tidier,
not broken. Knowing where Copilot is weak tells you where to read yourself.

## How it works

### Length

Microsoft's FAQ says Copilot in Word is **limited in the number of words it can process per prompt**.
The summary page adds that Copilot takes the whole document into account but **doesn't always cite
later content**. Neither page gives the number. You don't need it: the longer the document, the more you
ask about a section by name.

### Language

Copilot in Word supports fewer languages than Word itself, and Microsoft says quality is **highest in
English**. An answer in another language may still be fluent, so fluency tells you nothing.

### What isn't plain text

<!-- verified tenant=2026-10 -->
Microsoft's pages on Copilot in Word don't say how it treats **tracked changes**, **comment threads**,
**embedded objects** such as a pasted Excel table, or **text inside images**. Don't
assume it sees them the way you do on screen.
<!-- /verified -->

Formatting is related. A red cell, a step in bold capitals, a struck-through limit: each carries meaning
for you, but Copilot works with the words. Say what matters in words, or it may not survive a rewrite.

### What it can't open

Copilot works within your own permissions: it only uses content you could already open
({{topic:visibility}}). When a file is encrypted with a sensitivity label, it honours the rights that
label gives you ({{topic:sensitive}}). And your organisation can switch Copilot off in Word entirely,
through the privacy settings for connected experiences.

### What it can't judge

Microsoft says Copilot in Word **can't understand meaning or evaluate accuracy**, and it
can make mistakes or misread facts. It can tell you what the document says. Whether the document is
right, current or applicable is still your call.

## In practice at In Company

### Reviewing a draft with tracked changes

Engineering change `ECN70000042` is released, and a draft of revision C of `SWI70000318` is circulating
with tracked changes on. It adds an ultrasonic check before cladding in section 4 and tightens the
porosity limit in section 5. You're asked to review it.

The tempting prompt is *"summarise what changed in this revision"*. Given the unknown above, you don't
know whether Copilot reads a deletion as gone, as still there, or at all. So:

1. **Use Word's own review tools for what changed.** Tracked changes and *Compare* show it exactly.
2. **Use Copilot on sections.** *"Quote the porosity limit in section 5"*, then read it in place, with
   the markup showing.
3. **Read the numbers yourself.** A tightened limit is exactly the kind of detail a paraphrase blurs.

## Using it well

- **Ask about sections, not whole long documents.**
- **Resolve or show tracked changes deliberately** before you ask, and know which you did.
- **Read embedded tables and figures yourself.**
- **Say it in words**, not in colour or bold.
- **Check harder outside English.**
- **Treat "it can't do that" as information.** It may be a permission, a label or a setting, and the
  answer is different for each.

## Prompts to try

### Length: later sections get less (before and after)

**Start from:** `SOP70000101` open in Word.

**Weak prompt:**

```text
Summarise this SOP.
```

**What came back:** four bullets on raising and recording a QN, one line on *Priority*, nothing on
*Disposition* or *Closure*.

**Improved prompt:**

```text
Summarise only the Disposition section of this SOP in three bullets. Quote the sentence that says who decides the disposition.
```

**Check:** the quote is in *Disposition* and names the quality engineer assigned to the QN.

### Formatting: a hold point marked only in red

**Start from:** a passage whose hold points, steps 3 and 6, are shown only by red bold text, selected.

```text
Rewrite this passage shorter. Steps 3 and 6 are hold points. Start each of those steps with the words "HOLD POINT:" and keep them in the rewrite.
```

**Check:** choose **Insert below** ({{topic:wordmake}}), and count the hold points in both versions.

### Language: a fluent answer in Portuguese

**Start from:** `SWI70000318` open in Word.

```text
Responda em português: qual é a espessura mínima do revestimento na seção 5? Cite também a frase original em inglês, exatamente como está no documento.
```

**Check:** find the English sentence in section 5, and that the Portuguese answer keeps *at every
measurement point*.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| The summary thins out towards the end | The per-prompt limit, and fewer citations to later content | Ask about later sections by name |
| A rewrite lost a **HOLD POINT** | The meaning was in the formatting | State it in words, then rewrite |
| *"What changed?"* gives a confident wrong list | How it reads tracked changes isn't documented | Use Word's review and compare tools |
| Copilot won't work on a file | Its label restricts what you may do, or Copilot is off | Ask whoever owns the label or the setting |

## Key terms

**Per-prompt limit**: the cap on how many words Copilot in Word processes for one request.

**Tracked changes**: Word's record of edits. How Copilot treats it isn't documented.

**Sensitivity label**: your organisation's classification on a file, which can limit what Copilot does
with it.
