## TL;DR

**Microsoft Copilot Chat** is the assistant that isn't inside any one document, and everyone with a
work account has it. It answers from your **work content**, the **web** and whatever you give it. Use it
for questions that span more than one file, and check which of those an answer came from.

## Why it matters

Copilot in Word knows the document you have open. Chat is where you go when you don't know which
document holds the answer, or when it's spread across several.

It's also where the source matters most. The same question can come back grounded in the In Company
procedures, or as a fluent summary of what the internet says. Only one is about your company, and the
citations tell you which you got.

## How it works

### Where you find it

<!-- verified tenant=2026-10 -->
Microsoft lists these ways in: the web at `copilot.cloud.microsoft`, the Microsoft Copilot app on
desktop and mobile, the Copilot icon in the Edge browser, and Copilot Chat in Teams and Outlook. Sign in
with your **work** account, not a personal one ({{topic:sensitive}}).
<!-- /verified -->

### What it answers from

<!-- verified tenant=2026-10 -->
Signed in with your work account, Chat answers from:

- a search of your documents, mail, chats and meetings, within your permissions ({{topic:tenantgrounding}});
- the web;
- files you paste, upload or select, and the mail or chat you have open in Outlook or Teams.

Searching your work content is what makes it a work assistant. If it's switched off, Chat answers from
the web and your files only.
<!-- /verified -->

All of it comes with the same enterprise data protection, as long as you're signed in with your work
account.

### Is yours searching your work?

A quick test, in the browser or the Copilot app: ask *"Which documents on our SharePoint sites mention
PRJ-2031?"*. It should list and cite files. If it says it can't, or answers in general terms, check
that work grounding is on and that you're signed in with your work account. (Not in Outlook: Copilot
there sees your own mailbox either way.)

### Choosing a model

<!-- verified tenant=2026-10 -->
Chat offers three modes: **Auto**, which picks for you, **Quick Response** and **Think deeper**.
Nothing in this course depends on which one answered: the habits are the same.
<!-- /verified -->

## In practice at In Company

### Which document covers weld prep inspection?

You ask:

> *Which document covers weld preparation and inspection for cladding on XT valve bodies? Give me the
> document number and section, and cite it.*

The answer names work instruction `SWI70000318`, *Cladding Preparation and Inspection*: section 4 for
preparation, section 5 for inspection. It cites the PDF in the Controlled Documents library, and also
mentions the *Weld Overlay Acceptance Criteria* page on the Standards site.

Now **check the citations**. Open `SWI70000318`: is it the
released revision, and do sections 4 and 5 say what the answer claims? Open the Standards page: it says
the work instruction governs where the two differ, so it's a summary. Use the work instruction.

If the answer names no In Company document at all, it came from the web, however much it sounds like a
procedure. Attach `SWI70000318` and ask about the file.

### Pulling a job together

> *What's happened on PRJ-2031 this week? Use my mail and Teams chats, and list open questions with who
> raised them.*

Treat the answer as a map: open the messages it cites before acting.

## Using it well

- **Check where an answer came from** before you trust it about your own work.
- **Ask for the document number and section**, and open the citation.
- **Attach the file when you know which one it is.** Searching is for when you don't.
- **Start a new chat for a new topic.** Old turns stay in the context ({{topic:context}}).

## Prompts to try

Everything in {{module:prompting}} applies to these.

### Name the source you want (before and after)

**Start from:** a new chat, signed in with your work account.

**Weak prompt:**

```text
What PPE do I need for cladding?
```

**What came back:** a general list from the web, citing nothing from In Company.

**Improved prompt:**

```text
What do In Company's plant safety and PPE rules on SharePoint require in the cladding cell? Quote the rule and cite the page. If the page doesn't cover the cladding cell, say so.
```

**Check:** the citation opens the plant safety page, and the quoted rule is on it.

### Two sources side by side

**Start from:** a new chat, with work grounding on.

```text
Compare what SWI70000318 section 5.2 and the Weld Overlay Acceptance Criteria page on the Standards site say about indications on sealing surfaces. Show them side by side, cite both, and say which one governs where they differ.
```

**Check:** open both citations, and act on the one that governs.

### Only the file you gave it

**Start from:** a new chat with the PDF of `SWI70000318` uploaded.

```text
Using only the attached file, list every limit in section 5 with its unit and the sentence it comes from, quoted exactly. Don't add any limit the file doesn't contain.
```

**Check:** find each quoted sentence in the PDF. A limit with no sentence behind it was invented.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| A polished answer that never mentions In Company's documents | It answered from the web | Attach the document, or ask again naming it |
| "I can't access your files" | Work grounding off, or a personal account | See *Is yours searching your work?* |
| The answer cites a summary page, not the procedure | Both were found; the summary ranked well | Ask again naming the governing document |

## Key terms

**Microsoft Copilot Chat**: Microsoft's work chat assistant, for everyone with a work account.

**Auto**: Chat choosing the model for you.

**Web grounding**: answering from a web search, not your organisation's content.
