## TL;DR

A generated deck takes its look from the **template** it was built on, so the template you start from
decides most of your rework. Copilot uses the template's **sample slides, placeholders, theme colours
and theme fonts**. It doesn't use one-off formatting, and it doesn't resize text that overflows. Start
from In Company's template or brand kit, then check what generation doesn't fix: overflow, images and
layout fit.

## Why it matters

"On-brand" sounds like a promise. Microsoft's page is more careful. It describes what Copilot *reads*
from a template, and what happens when the template doesn't give it enough. Knowing the difference saves
slides presented with text running off the edge.

## How it works

### Start from the template, or pick a brand

Open In Company's template before you ask Copilot for anything.

<!-- verified tenant=2026-10 -->
If your organisation has set up a **brand kit**, you can choose it in the Copilot pane: select **+**,
then **Select brand**, and pick the kit. Copilot then generates with that kit's templates, colours,
fonts and assets.
<!-- /verified -->

### What Copilot takes from a template, and what it ignores

| Copilot uses | Copilot doesn't use |
|---|---|
| The **sample slides** in the template and their layouts | **One-off formatting**: a colour or font someone set by hand on one slide |
| **Placeholders**: their type, position and size | The **wording of placeholder text**. It is styling only, not an instruction |
| **Theme colours and theme fonts** | **Instructions** typed onto template slides, such as *"put the logo here"* |
| Text, shapes, images and charts on the sample slides | |

If the template has too few sample slides, Microsoft says Copilot **falls back to the Slide Master**,
giving plainer layouts. And a look that depends on manual formatting won't pass on.

### What generation doesn't fix

- **Overflowing text.** Microsoft says Copilot doesn't resize fonts or placeholders when the text is
  longer than the space.
- **Images.** Copilot uses licensed stock images or generates new ones from the slide content. A
  generated image is marked *"AI-generated"* in the speaker notes. Either kind can be irrelevant or
  misleading, and Microsoft says design suggestions should be reviewed before use.
- **Fit.** A layout can be on-brand and still wrong for the content: a three-column layout for one
  point, a photo slide for a table.

### Whose job the template is

Making a template Copilot uses well is its owner's job: enough sample slides, real placeholders rather
than text boxes, theme colours and fonts set in the Slide Master.

## In practice at In Company

You open In Company's corporate template and build the `SOP70000101` briefing from it
({{topic:pptmake}}). The title slide, colours and fonts are right. Then check:

1. **Slide 3**, *How priority is set*, has text running past its box. Cut the text to what a
   supervisor needs, in the SOP's wording, rather than shrinking the font.
2. **Slide 2** has a stock photo of a hard hat on a building site, which says nothing about quality
   notifications. Delete it, or use a photo the plant has approved.
3. **Slide 5** uses a plain layout unlike the rest: the template may lack a sample slide for it. Pick a
   layout yourself, and tell the template's owner.

The deck now looks like In Company's. What it *says* still needs checking.

## Using it well

- **Cut words to fix overflow**, not the font.
- **Check every image**, and read the speaker notes for *"AI-generated"*.
- **Report a weak template** to its owner, rather than fixing every deck.

## Prompts to try

<!-- unknown since=2026-12 -->
That Copilot follows layout, image and length instructions in the pane, and edits a slide you name.
If not, edit by hand.
<!-- /unknown -->

### Tell it what the template can't (before and after)

**Start from:** a new deck from In Company's template, in **Agent Mode**, refining the outline.

**Weak prompt:**

```text
Make it look professional.
```

**What came back:** a stock photo on most slides, each one to check.

**Improved prompt:**

```text
Use only this template's layouts. Don't add images. Keep each slide to four bullets of at most ten words, so the text fits its placeholder.
```

**Check:** every slide for overflow anyway.

### Cut the overflow, not the font

**Start from:** slide 3 of the briefing, its text running out of its box.

```text
On slide 3, cut the text to three bullets that fit the box. Keep the SOP's wording for the priority levels. Don't change the font size.
```

**Check:** the slide, and its wording against `SOP70000101`.

### A layout that fits the content

**Start from:** the same deck, with slide 5 in a plain layout.

```text
Change slide 5 to the layout slides 3 and 4 use, from this template. Keep its text as it is.
```

**Check:** that the text is unchanged. If no layout fits, tell the template's owner.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| A deck in default colours and fonts | It was started from a blank presentation | Start again from the template, or select the brand kit |
| Plain layouts that don't match the template | Too few sample slides, so Copilot fell back to the Slide Master | Choose a layout yourself; tell the template's owner |
| An irrelevant or invented-looking picture | Images are stock or generated from slide text | Delete or replace it |

## Key terms

**Template**: a `.potx` or `.pptx` file that sets a deck's layouts, colours and fonts.

**Brand kit**: an organisation's approved templates, colours, fonts and assets, chosen in the Copilot pane.

**Slide Master**: the slide that defines a template's base layouts and theme.

**Placeholder**: a box in a layout that is meant to be filled, such as a title or a picture.
