## TL;DR

The best use of Copilot in PowerPoint is a first draft built **from a document you already have**,
not from a one-line description. Copilot shows you an **outline** before it makes any slides, and
that's the cheapest place to cut. Expect to cut: a draft deck is generous with slides and short on
judgement about which ones matter.

## Why it matters

A deck from a description has the problem of a Word draft from one ({{topic:wordmake}}): the model writes
what is *likely* ({{topic:llm}}), and a likely procedure is not In Company's procedure. Starting from the
document fixes most of that. What's left is subtler: slides compress, and compression is where a
qualifier or a name quietly disappears.

## How it works

### Starting a deck

<!-- verified tenant=2026-10 -->
In PowerPoint for the desktop, open a new presentation (ideally from your organisation's template,
see {{topic:pptbrand}}) and select the **Copilot** icon. Choose **Add content**, then **Agent Mode**,
and describe the presentation you want, or reference the file to build it from. Copilot may ask
questions first, such as who the audience is and what style you want. It then shows an **outline**,
which you can refine in the chat. Only when you approve it does it generate the slides.
<!-- /verified -->

### From a file

Microsoft names what it can build from: a **Word** document and, where it's offered, a **PDF**. Its
notes on doing it well:

<!-- verified tenant=2026-10 -->
- **One file at a time.** A deck is built from a single file.
- **Word documents work best under 24 MB.**
- **Headings help.** A document that uses Word's heading styles gives Copilot its structure.
- **When you reference a file, you can't add more instructions in the same prompt.** Give the
  audience, length and emphasis afterwards, while refining the outline.
- **You need permission to open the file** yourself.
<!-- /verified -->

### The outline is the checkpoint

| Stage | What you can change | Cost of a change |
|---|---|---|
| Outline | Which slides exist, their order, their titles | One sentence in the chat |
| Slides | Wording, layout, images | Slide by slide |
| Presented | Nothing | Whatever the audience believed |

## In practice at In Company

The quality lead asks for a short briefing for shift supervisors on `SOP70000101` *Quality
Notification Handling*: when to raise a QN, how its priority is set, and who decides what happens to the part.

Open a new deck from In Company's template, open Copilot, and reference `SOP70000101`. Copilot asks who the
deck is for. Answer in the chat:

> *Shift supervisors. Six slides at most: when to raise a QN, how priority is set, who decides the
> disposition, and where to find the full SOP. Keep the SOP's wording for roles and priorities.*

The first outline has eleven slides, one per section of the SOP, *Purpose*, *Scope* and *References*
included. Cut them in the chat: *"Remove Purpose, Scope, Definitions and References. Merge Raising a QN
and Recording the defect."* Six titles remain. Approve them.

Now read every slide against the SOP. Slide 4 reads *"Disposition: agreed between the supervisor and
quality"*. The SOP says the disposition belongs to **the quality engineer assigned to the QN**. The
bullet kept the topic and lost the person. Fix it by hand, in the SOP's words.

The last slide sends people to the source: *"`SOP70000101` governs. This briefing doesn't replace it."*

## Using it well

- **Build from the document**, not from a description, whenever the document exists.
- **Read each slide against the source**: names, roles, numbers and limits first.
- **End with the governing document.** A briefing summarises; the SOP rules.

## Prompts to try

### A toolbox talk from a work instruction (before and after)

**Start from:** a new deck in **Agent Mode**, with the Word copy of `SWI70000318` referenced. Copilot
asks who it's for.

**Weak prompt:**

```text
New operators.
```

**What came back:** an outline of twelve slides, one per section, *Revision history* included.

**Improved prompt:**

```text
New cladding operators, for a ten-minute talk. Five slides at most: preparation, the overlay thickness check, visual and dye-penetrant inspection, and where to find SWI70000318. Keep every limit exactly as the document words it.
```

**Check:** each limit on the slides against sections 5 and 5.2.

### Cut at the outline

**Start from:** an outline Copilot has proposed.

```text
Remove every slide that isn't about what the audience does. Merge slides that repeat a point. Show me the new outline before making any slides.
```

**Check:** the titles, before you approve.

### Speaker notes someone will read aloud

**Start from:** the generated deck.

<!-- unknown since=2026-12 -->
That Copilot writes notes for a deck it has already built, when asked in the pane. If it doesn't,
write them yourself.
<!-- /unknown -->

```text
Write speaker notes for each slide, two sentences at most, using only what the slide says. Don't add numbers, names or document references.
```

**Check:** read each note aloud against its slide.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| One slide per section, *Scope* and *References* included | The outline mirrors the document's structure | Cut and merge in the chat before approving |
| *"Agreed between the supervisor and quality"* | Compression dropped who decides | Restore the source wording for roles and limits |
| Your instructions were ignored | They were in the same prompt as the file reference | Reference the file, then give instructions in a follow-up |

## Key terms

**Outline**: the list of slide titles Copilot proposes before it generates any slides.

**Agent Mode**: the Copilot mode in PowerPoint that plans a deck with you, outline first, then builds
it.

**Briefing deck**: a short presentation that summarises a document for one audience, and points back
to it.
