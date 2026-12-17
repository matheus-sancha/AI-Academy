## TL;DR

Copilot in Word answers questions about the document you have open: what it covers, where a
requirement is stated, what a section asks of you. It reads the whole file, but it answers in its own
words, and a paraphrase of a procedure is not the procedure. Ask narrow questions, ask it to quote the
passage and name the section, and read that passage yourself before you act on it.

## Why it matters

Controlled documents are long, and you usually need one step of them. Copilot in Word gets you to the
right page fast. It is less good at telling you exactly what that page says. A summary that drops *"at
every measurement point"* from an acceptance criterion still reads perfectly well, and it changes what
gets accepted.

## How it works

### Where you find it

<!-- verified tenant=2026-10 -->
Open the document and select the **Copilot** button in the corner of the page. Copilot opens in a pane
beside the document, in a mode that can edit it; select **Chat only** when you want answers without
changes. Some documents also open with a summary at the top: depending on your organisation's
settings, Word makes one automatically for files of at least 200 words saved in OneDrive or SharePoint.
Select **View more** to read all of it, or **Summary** to make one yourself.
<!-- /verified -->

### What it answers from

The open document is the context ({{topic:context}}), and unless you bring in another file it is all
Copilot reads. Microsoft says it takes the whole document into account, but **doesn't always cite later
content**, so a point near the end can arrive uncited. Ask whether it's the current revision, and it
can only read the revision letter printed in the file.

### Three kinds of question

| You ask | You get | How far to trust it |
|---|---|---|
| **Summarise:** *"Summarise this in five bullets."* | The gist | Enough to decide what to read. Never enough to act on |
| **Locate:** *"Which section covers this? Quote the sentence."* | A pointer and a quote | Good, because you can check it in seconds |
| **Judge:** *"Is a 2.8 mm reading acceptable?"* | A verdict | Weakest. Get the quote and decide yourself |

Asking for a quote rather than a paraphrase is the habit from {{topic:hallucination}}: a quote is
either in the document or it isn't.

## In practice at In Company

### Summarising `SWI70000318`

You open the Word copy of work instruction `SWI70000318`, *Cladding Preparation and Inspection*. The
summary at the top gives five bullets, one of which says *"Check finished overlay thickness against the
minimum in section 5."*

Now ask the narrow question, in Chat only:

> *Which section gives the minimum overlay thickness on XT valve body bores? Quote the sentence exactly
> and give the section number.*

Copilot names section 5 and quotes: *"not less than 3.0 mm at every measurement point."* Go to section
5 and read the sentence in place. *At every measurement point* is the requirement: a bore whose readings
average 3.1 mm with one at 2.8 mm does not pass. An answer saying *"minimum thickness 3.0 mm"* wasn't
wrong. It just wasn't enough to sign against. Copilot found the rule; applying it is yours, because you sign
the inspection record.

## Using it well

- **Open the document you mean.** That file is the source.
- **Ask for the section number and the exact words.** Then read them in place.
- **Read the summary as a table of contents.** It tells you where to go, not what it says.
- **Check the revision outside Copilot.** The file's own word for it is not proof.

## Prompts to try

Each one starts from `SWI70000318` open in Word, with the pane in **Chat only**.

### Every limit, with what it applies to (before and after)

**Weak prompt:**

```text
What's the limit for indications?
```

**What came back:** one figure, 1.5 mm, and no word on which surface it applies to.

**Improved prompt:**

```text
Section 5.2 gives limits for indications on clad surfaces. Quote each limit exactly, with the surface it applies to and the table it is in.
```

**Check:** both tables in section 5.2, in place: 0.8 mm on sealing surfaces, 1.5 mm on
non-sealing ones.

### Is it in the document?

```text
Does this document have an appendix B? If it doesn't, say so. Don't describe what one would usually contain.
```

**Check:** the right answer is no: `SWI70000318` has no appendix B.

### What a section asks of you

```text
List what section 4 asks the operator to do, as numbered steps. Under each step, quote the sentence it comes from.
```

**Check:** find each quote in section 4. A step with no quote behind it is Copilot's, not the
document's.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| The summary barely mentions the last sections | It doesn't always cite later content | Ask about that section by name |
| The answer is right in spirit and wrong in detail | A paraphrase dropped a qualifier | Ask for the exact sentence, then read it in place |
| Copilot changed the document when you only asked something | The pane was in its editing mode | Undo, then switch to **Chat only** |
| *"Yes, this is the current revision"* | It read the revision letter in the file | Check the released revision |

## Key terms

**Summary**: Copilot's short overview of the open document, shown at the top or made on request.

**Chat only**: a mode of the Copilot pane in Word that answers without editing the document.

**Quote**: the document's own words, which you can check, unlike a paraphrase.
