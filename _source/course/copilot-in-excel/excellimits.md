## TL;DR

Copilot in Excel's default mode **changes your workbook directly**, and in a shared file others see
the changes. Microsoft says it makes mistakes and shouldn't be used for sensitive decisions. Some files
it won't work in, and how it copes with messy layouts isn't documented. Keep sheets tidy, work on
a copy when it matters, and decide for yourself.

## Why it matters

In Excel's default mode Copilot acts first: it adds sheets, fills columns, reformats ranges. A mistake
can be in the file, in front of colleagues, before you've read it. And results from a messy sheet aren't
flagged as unreliable.

## How it works

### It edits the file

Edit mode is the default. Once Copilot's changes are saved, **anyone with access to the file sees them**,
co-authors included. You can undo, or restore an earlier version.

<!-- verified tenant=2026-10 -->
Copilot in Excel works with AutoSave on or off. To try something without saving it into the workbook,
turn **AutoSave** off first. Use **Plan** mode to see the steps before anything changes, and **Chat
only** when you want no changes at all.
<!-- /verified -->

### It can be wrong, fluently

Microsoft's FAQ says Copilot *"can sometimes make mistakes, misinterpret information, or produce
inaccurate results"*, explains itself fluently even when wrong, and should be avoided *"for decisions in
sensitive areas such as finance, legal, or medical topics."* Accepting material belongs on that list.
Copilot can sort, count and flag; whoever signs decides.

### Files it won't work in

<!-- verified tenant=2026-10 -->
- **Calculation set to manual.** Copilot only edits when **Calculation Options** are **Automatic**.
- **A file checked out in SharePoint.** You get *"Unsupported file state"*. Check the file back in,
  or open it in Excel for the web. If a site requires check-out for editing, Copilot in desktop Excel
  won't work on its files.
- **An unsupported format**, such as Strict Open XML. Save as an ordinary Excel Workbook (`.xlsx`).
<!-- /verified -->

### Messy layouts

<!-- verified tenant=2026-10 -->
Microsoft's pages on Copilot in Excel don't say how it handles **merged cells**, **blank rows** inside
the data, **several tables on one sheet**, or **numbers stored as text**. Don't
assume it reads such a sheet the way you do.
<!-- /verified -->

Naming the columns gives better results, Microsoft says, and a column needs a header to be named. A
tidy sheet keeps Copilot's work checkable.

### Language

Microsoft says Copilot in Excel was trained mostly on English sources and may do less well when the
prompt **or the data** is in another language.

## In practice at In Company

A supplier sends a summary spreadsheet with its material certificates. The top row is a merged title. The
headers are on row 3. There's a blank row between heats, and the strengths read *"520 MPa"*.

Before asking anything, **copy it** and work on your copy. **Tidy it**: one header row, no title or
blank rows, units in the headers and numbers in the cells, then **Format as Table** (the prompts below
help). If Copilot refuses to edit, **check the calculation setting**.

Then ask your question in Chat only, and check the answer by sorting. A flagged heat is a reason to read
the certificate, not a rejection.

## Using it well

- **Work on a copy** of a shared or important workbook, or turn AutoSave off first.
- **Use Plan or Chat only** when you're unsure what should change.
- **Tidy before you ask.**
- **Read every change** before you save it.
- **Keep decisions with people.** Copilot flags; someone accountable decides.

## Prompts to try

**Edit mode acts first.** *Start from:* your copy of the supplier's spreadsheet, with the pane in
**Plan**.

```text
Plan how you would remove the merged title row and the blank rows from this sheet. List each step
and the rows it touches. Don't change anything yet.
```

*Check:* each step names rows you can see, and the sheet is unchanged until you approve.

**Text numbers.** *Start from:* the same copy, in Edit mode, AutoSave off.

```text
In the Yield strength and Tensile strength columns, remove the text " MPa" from every cell so only
the number is left, and add (MPa) to each header. Don't change any other column.
```

*Check:* the columns sort as numbers; compare three cells with the original.

**Before and after: a decision.** *Start from:* the tidy table, in **Chat only**.

```text
Which of these heats should we reject?
```

*What came back:* two heats listed *"to reject"*, worded as a decision. *Improved:*

```text
Which heats have a Yield strength (MPa) below 485? List each with its certificate number. Don't
recommend accepting or rejecting any of them.
```

*Check:* sort the column, then read those certificates yourself. The decision stays with whoever signs
off.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| Colleagues see changes you didn't mean to make | Edit mode changed a shared file, and it was saved | Undo or restore a previous version; work on a copy next time |
| Copilot won't edit the workbook | Calculation is set to manual | Set **Calculation Options** to **Automatic** |
| *"Unsupported file state"* | The file is checked out, or in an old format | Check it in, use Excel for the web, or save as `.xlsx` |
| Odd results from a supplier's sheet | Merged cells, blank rows or text numbers, which Microsoft doesn't document | Tidy it into one table, then ask again |
| A confident answer used for an acceptance decision | The decision was handed to Copilot | Use the answer to find rows; decide against the requirement |

## Key terms

**Edit mode**: the default mode, in which Copilot changes the workbook directly.

**Calculation Options**: Excel's setting for when formulas recalculate. Copilot only edits when it is
Automatic.

**Tidy sheet**: one table, one header row, one kind of value per column, no blank rows.
