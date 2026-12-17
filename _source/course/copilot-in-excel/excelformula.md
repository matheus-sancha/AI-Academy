## TL;DR

Copilot explains a formula you don't understand and proposes one for a result you describe. Both need
checking. Read the formula against what you asked
for, and test it on rows whose answer you know, including one exactly on a limit.
A formula that's wrong the same way on every row looks perfectly right in a chart.

## Why it matters

A wrong formula is wrong on every row it fills, including rows added later, and tidy results look more
trustworthy than prose. Most formula mistakes
raise no error; they answer a different question: `>` where you needed `>=`, the tensile column instead
of the yield column, a limit typed into the formula that nobody updates.

## How it works

### Three ways Copilot writes formulas

<!-- verified tenant=2026-10 -->
- **In the Copilot pane.** Describe the column you want (*"add a column that…"*), and Copilot adds it
  and explains how the formula works. It can also build a lookup from another sheet, typically with
  `XLOOKUP`.
- **Formula completion.** Type `=` in a cell and Copilot suggests a whole formula from the headers,
  nearby cells and tables, with a preview of the result and a short explanation.
- **Formula by example.** Type a few values that follow a pattern and Copilot suggests one formula to
  fill the rest of the column.

Both suggestion features can be turned off: in Excel for Windows, **File** > **Options** > **Copilot**;
on the web, **File** > **Options** > **Copilot Settings**.
<!-- /verified -->

### Explaining a formula

Select a cell and ask Copilot to explain its formula, or name the cell (*"Explain the formula in D3"*).
It's the low-risk use: the formula bar shows the formula in full to check the explanation against.

### Reading a formula

Every formula starts with `=` and holds up to four kinds of thing: **functions** (`IF`, `SUM`),
**references** to cells or columns, **constants** (`485`) and **operators** (`>=`). Check three:

1. **The references.** Is it reading the column you meant?
2. **The operators.** Does *"at least"* appear as `>=`, not `>`?
3. **The constants.** Is the limit right, and should it be in the formula at all?

Microsoft advises putting a constant in its own cell and referring to it, so a limit has one place to
read and change.

### Testing a formula

Test it on rows whose answer you already know:

- one row clearly passing,
- one clearly failing,
- one **exactly on the limit**,
- one with a **blank** cell.

Most wrong formulas fail one of those four.

## In practice at In Company

A table holds ten supplier material certificates, with a *Yield strength (MPa)* column. The purchase
specification calls for at least 485 MPa. You ask Copilot:

```text
Add a column called Yield check that says OK if Yield strength (MPa) meets the minimum in cell J1,
and CHECK if it doesn't or if the cell is blank.
```

Cell J1 holds `485`, labelled *Minimum yield (MPa)*. Copilot adds the column. Read the formula. Suppose
part of it is `[@[Yield strength (MPa)]]>J1`. *Meets the minimum* means `>=`, so a certificate at exactly
485 MPa gets CHECK. That error is cautious. Reading the tensile column instead would mark weak heats OK.

Then test it. Type `485` into a spare row: OK? Clear it: CHECK? Try a known failing value. Then delete
the test row. *OK* means one number meets one limit, not
that the certificate is accepted.

## Using it well

- **Describe the result, the columns and the limit** in the prompt, by name ({{topic:clarity}}).
- **Keep limits in their own labelled cells**, and ask Copilot to refer to them.
- **Read the formula before the results**: references, operators, constants.
- **Test four known rows**: pass, fail, on the limit, blank.
- **Ask for an explanation** of any formula you inherit.

## Prompts to try

**Explain an inherited formula.** *Start from:* the cell selected, with the pane in **Chat only**.

```text
Explain the formula in the selected cell step by step. Name each column it reads, each constant it
uses and what it returns for a blank cell.
```

*Check:* the explanation against the formula bar: references, operators, constants.

**Add a calculated column.** *Start from:* the certificate table, with `485` in J1.

```text
Add a column called Margin (MPa) that subtracts the value in cell J1 from Yield strength (MPa).
Refer to J1; don't type the number. Leave the cell blank if the yield value is blank.
```

*Check:* 485 gives 0, a blank stays blank, and one row matches your own subtraction.

**Before and after: a vague check.** *Start from:* the same table.

```text
Add a column that flags bad certificates.
```

*What came back:* a formula testing *Tensile strength (MPa)* against `485`, typed into the formula.
*Improved:*

```text
Add a column called Yield check that says OK if Yield strength (MPa) is at least the value in cell
J1, and CHECK if it is lower or blank. Refer to J1.
```

*Check:* it reads the yield column, uses `>=` and refers to J1. Test 485 and a blank.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| A value exactly on the limit is flagged | `>` where *at least* needed `>=` | Read the operators; test a value on the limit |
| Every result looks plausible, and some are wrong | The formula reads the wrong column | Read the references; test a row you know |
| The limit changed and the column didn't | The limit was typed into the formula | Keep it in a labelled cell and refer to it |
| Blanks pass the check | The formula never tested for an empty cell | Say what blanks should give, then test one |
| A suggested formula went in unread | Formula completion offers formulas as you type | Read it like any other formula, or turn suggestions off |

## Key terms

**Formula**: a calculation in a cell, starting with `=`, built from functions, references, constants
and operators.

**Formula completion**: Copilot suggesting a whole formula as you type `=`.

**Formula by example**: Copilot turning a few typed example values into one formula for the column.
