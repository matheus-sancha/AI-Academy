## TL;DR

Copilot in Word does two kinds of writing: it **drafts** from a description, and it **reworks** a
passage you already have: shorter, plainer, more formal, or a table. Reworking is stronger, because the
content is already yours. Drafting from a description is weaker, because nothing constrains it. Either
way you choose what stays, and you answer for it.

## Why it matters

Copilot helps with a blank page and with a dense paragraph, and the risk differs. A rework can quietly drop a word that mattered. A draft
from a description can fill a note with numbers that look right and aren't
In Company's, because the model writes what is *likely* ({{topic:llm}}), and a likely thickness is not your
thickness.

## How it works

### Drafting

<!-- verified tenant=2026-10 -->
Place the cursor where the new text should go, or open a blank document, then open Copilot and
describe what you want: topic, audience, tone, format and length. Select **Generate**. You can keep
the result, discard it, regenerate it, or refine it with a follow-up prompt. To draft from a particular
file, type **/** and choose it, if it's available.
<!-- /verified -->

### Reworking

<!-- verified tenant=2026-10 -->
Select the text, then open Copilot from the small toolbar that appears beside the selection, or from
the document. Use **Auto Rewrite**, or ask for what you want: *"shorter"*, *"plainer, for new
operators"*, *"turn this into a table with columns step, check and limit"*. Then choose **Replace**,
**Insert below** or **Regenerate**.
<!-- /verified -->

### What the content comes from

| You start from | What fills the page | Typical failure |
|---|---|---|
| A description only | The model's sense of what is likely | Invented specifics: limits, steps, document numbers |
| A file you reference with **/** | That file, as far as the prompt holds it there | Things added that the file never said |
| Text you selected | Your own text | A qualifier dropped or softened in the rewording |

The more of the content is yours before Copilot starts, the less it invents: grounding
({{topic:hallucination}}) applied to writing.

## In practice at In Company

### A note for new cladding operators

You need a one-page note that walks new operators through cladding inspection. The quick version:

> *Write a one-page note for new operators about cladding inspection.*

It comes back well organised, and says the minimum overlay thickness is **2.5 mm**.
Nothing told it In Company's number, so it wrote a plausible one. Discard it.

The grounded version names the source and the limits on it:

> *Draft a one-page note for new cladding operators from /SWI70000318, sections 4 and 5. Keep every
> number and limit exactly as written in the document. Don't add any requirement it doesn't contain.
> End with: "Section 5 of SWI70000318 governs."*

Now the minimum reads *"not less than 3.0 mm at every measurement point"*, because it came from the
document. Check it anyway, with every other number.

The note isn't a controlled document, which is why its last line points to the work instruction.

## Using it well

- **Draft from a file, not a description**, whenever the content exists somewhere.
- **Say what not to add.** *"Don't add requirements"* and *"keep every number as written"* are
  constraints a draft needs ({{topic:clarity}}).
- **Prefer a rework to a draft.** Write the rough content yourself and let Copilot fix the shape.
- **Use Insert below when the wording matters**, and compare before you delete anything.
- **Check every number, name and document reference** against the source. Microsoft's own guidance
  says the same: you decide what to keep, revise or remove.
- **Iterate in follow-ups** rather than regenerating and hoping ({{topic:iterate}}).

## Prompts to try

### A handover note from a QN (before and after)

**Start from:** the text of QN `300001234` pasted into a document and selected.

**Weak prompt:**

```text
Turn this into a handover note.
```

**What came back:** a tidy note with a likely cause and a release date. The QN records neither.

**Improved prompt:**

```text
Turn this QN text into a five-line handover note for the next shift: the unit, the work order, what was found, what is held, and who decides next. Where the QN doesn't say something, write "not recorded". Don't guess a cause or a date.
```

**Check:** each line against the QN. Cause and release date should read *not recorded*.

### Plainer, with the limits intact

**Start from:** a passage with a limit in it, selected.

```text
Rewrite this in plain English for new operators. Keep every number, unit and qualifier exactly as written, including "not less than" and "at every measurement point".
```

**Check:** choose **Insert below** and compare the limits word for word.

### A draft from the right file

**Start from:** a blank document. Type **/** to reference `DGL70000009`.

```text
From /DGL70000009, section 3, draft half a page for new operators on why the minimum overlay is 3.0 mm. Use only the figures in that section. End with: "SWI70000318 sets the requirement."
```

**Check:** the three figures against section 3, and that the draft explains the 3.0 mm without
claiming to set it.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| Plausible limits that aren't In Company's | Drafted from a description, with nothing to ground it | Reference the document with **/**, or write the numbers in yourself |
| *"Not less than 3.0 mm"* became *"about 3 mm"* | A plainer rewrite softened a qualifier | Insert below, compare, keep the original wording for limits |
| **/** doesn't offer the file | It isn't available to Copilot from where you are | Open the file, or paste the section in ({{topic:sensitive}}) |

## Key terms

**Draft**: new text Copilot writes from a prompt, optionally from a file you reference.

**Rework**: Copilot rewriting text you selected: shorter, plainer, another tone, or a table.

**Insert below**: keeps your original and puts Copilot's version underneath, so you can compare.
