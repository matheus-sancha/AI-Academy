## TL;DR

A controlled document has a required structure, and a draft that ignores it costs more to fix than it
saved. So start from the template, keep its headings, and use Copilot to **fill sections one at a
time** from a source, not to invent the shape. A Copilot draft is **not a released
revision**. It has no number and no approval, and it goes through the same review as anything you typed.

## Why it matters

At In Company, every new controlled document starts from `GWI70000027`, the *Controlled Document Authoring
Template*. Ask Copilot for *"a work instruction for
recording overlay thickness"* and you get its own headings and order, with
sections the template lacks and none it requires. Now you're fixing the shape before anyone can review
the content.

The second risk is quieter. A draft that Copilot has made look finished gets treated as finished.

## How it works

### Two ways to start from a template

<!-- verified tenant=2026-10 -->
**In Word:** open the template, then ask Copilot to draft into it. Microsoft lists this among Copilot in
Word's abilities: start from a template or an existing document and draft new content *while keeping
its formatting and structure*.

**From the Microsoft Copilot app:** select **Apps and more**, then **Create**. In *What do you want to
create?*, choose **Browse all templates**, or **Browse brand templates** for your organisation's own,
which appear only if your organisation has set them up.
<!-- /verified -->

<!-- verified tenant=2026-10 -->
If `GWI70000027` isn't under **Browse brand templates**, open it from wherever your team takes
controlled templates from.
<!-- /verified -->

### Fill, don't shape

| You ask | What Copilot decides |
|---|---|
| *"Write a work instruction for…"* | The headings, the order and the content |
| *"Fill the Scope section of this document from…"* | The content of one section, inside a structure that's already right |

Ask the second. It's {{topic:decompose}} applied to a document: one section, one
source, one prompt, checked before the next.

### What a draft is, and what it isn't

| | Released revision | Copilot draft |
|---|---|---|
| Has a document number and revision letter | Yes | No |
| Reviewed and approved | Yes | No |
| What work is done to | Yes | Never |

Copilot can't release anything, and doesn't know what is released.

## In practice at In Company

### A new Local Work Instruction

The cladding cell needs a Local Work Instruction (LWI) for recording overlay thickness readings. You
open `GWI70000027`. Its headings are *Purpose*, *Scope*, *References*, *Safety*, *Procedure*,
*Records* and *Revision history*. Don't ask Copilot for the whole document. Fill one section:

> *Fill the Procedure section of this document from /SWI70000318, section 5. Use numbered steps.
> Keep this document's headings, and don't add any. Where the source doesn't say something, write
> [TO CONFIRM] instead of guessing.*

Read the steps against section 5. Is the limit still *"not less than 3.0 mm at every measurement
point"*? Each `[TO CONFIRM]` is a question for the cell lead. Then move on to *Records*, with its own prompt.

### The sections to keep away from Copilot

- **References.** Check every document number Copilot writes. A number in the right format that
  doesn't exist is exactly the gap-filling of {{topic:hallucination}}.
- **Revision history and approvals.** Leave them empty. The release process fills them, and an
  invented approver or date is worse than a blank.

## Using it well

- **One section per prompt**, each with its source named.
- **Ask for a placeholder, not a guess**, where the source is silent.
- **Never let it fill numbers, revision letters, approvers or dates.**
- **Mark the file as a draft** until it's released, and review it as your own work.

## Prompts to try

### One section, scoped (before and after)

**Start from:** `GWI70000027` open as the new LWI.

**Weak prompt:**

```text
Write the Scope section.
```

**What came back:** a scope for all cladding at every In Company site.

**Improved prompt:**

```text
Fill the Scope section of this document. This LWI covers recording overlay thickness readings in the cladding cell only, under SWI70000318 section 5. Keep this document's headings. Where you'd need to guess, write [TO CONFIRM].
```

**Check:** the scope names the cell and the task, and nothing wider.

### Records that the Procedure asks for

**Start from:** the draft with *Procedure* filled and checked.

```text
Fill the Records section of this document. List only the records that the Procedure section asks for, one line each: what is recorded and where. Where the Procedure doesn't say where, write [TO CONFIRM].
```

**Check:** each record traces to a step in *Procedure*. A form number Copilot supplied is a guess.

### Has the structure held?

**Start from:** the finished draft, with the pane in **Chat only** ({{topic:wordask}}).

```text
List this document's headings in order. Compare them with: Purpose, Scope, References, Safety, Procedure, Records, Revision history. Name any heading that is missing, renamed or added.
```

**Check:** the headings yourself too. This is a quick check, not a sign-off.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| Headings renamed, reordered or added | You asked for the whole document | Fill one section at a time, and say *keep the headings* |
| *References* lists a document that doesn't exist | It filled a gap with a likely number | Check every number where documents are released |
| A draft circulates as if it were approved | It looks finished | Mark it as a draft and send it through review |

## Key terms

**Controlled document**: a document whose structure, review and release are governed, such as a work
instruction or an SOP.

**Template**: the document a new controlled document starts from. At In Company, `GWI70000027`.

**Released revision**: the approved version with a number and revision letter. Work is done to this,
never to a draft.
