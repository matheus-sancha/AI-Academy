---
title: How to use Copilot
level: basic
---

# How to use Copilot
An introduction to Microsoft Copilot in Chat, Word, Excel, PowerPoint, Outlook and Teams

Notes:
This deck takes 20 to 30 minutes, about two minutes a slide. It introduces the habits the Basic level of the course teaches, and points people to that level at the end.

Every example uses In Company, the course's fictional subsea equipment manufacturer: its documents, part numbers and quality notifications are invented. Say so at the start, so nobody goes looking for the documents.

The message to leave the room with: Copilot is fast and fluent, it is not always right, and a few habits make it worth using.

## What Copilot is
<!-- from: llm -->
- An assistant built on a large language model (LLM)
- The model predicts the next piece of text, a small chunk at a time
- It remembers nothing between requests: a chat feels continuous because Copilot sends it back each time
- It has no fact-checking step: a wrong answer costs it no more effort than a right one
- It has never seen In Company's documents, unless they reach it with your question

Notes:
Everything Copilot does, answering a question, summarising a work instruction, drafting an email, is one ability: given some text, predict what comes next.

That explains most surprises. It answers differently the second time, because prediction is probabilistic. It writes a plausible document number, because a plausible document number is what comes next. It does better with an example, because examples change what is likely.

What it has is an excellent sense of what sounds right. That makes it useful, and it is exactly why you still check its work.

Lesson: {{topic:llm}}.

## Why it invents things
<!-- from: hallucination -->
- A **hallucination** is a confident, fluent, wrong answer
- **Filling a gap**: nothing in front of it covers the question, so it writes what's likely
- **Blending**: it averages what it has seen about a topic into something that sounds standard
- **Misreading**: the right document was there, and it took the wrong row or value
- The fix is **grounding**: give it the source, ask it to answer only from that, with citations

Notes:
A hallucination isn't a malfunction. The model writes what is likely, and a likely-looking limit is likely. Rewording the question doesn't fix it, and a better model only reduces it.

The course's example: with work instruction SWI70000318 attached, someone asks what it requires before a clad sealing surface is released. The answer quotes 1.5 mm, which is the non-sealing table: sealing surfaces allow 0.8 mm. That's a misreading. It also says results go in appendix B, and the document has no appendix B. That's blending, and it's the dangerous one, because it reads as helpful detail.

Grounding changes what's likely: with the real text in front of it, the model is far more likely to reproduce it than invent. It's no guarantee, which is why citations matter.

Lesson: {{topic:hallucination}}.

## Where Copilot lives
<!-- from: m365chat, tenantgrounding -->
- **Copilot Chat**: on the web at `copilot.cloud.microsoft`, in the Microsoft Copilot app, in Edge, and in Teams and Outlook
- **Word, Excel and PowerPoint**: for the file you have open
- **Outlook and Teams**: for the thread, the chat or the meeting in front of you
- Signed in with your work account, it searches your documents, mail, chats and meetings, within your permissions
- Use Chat when you don't know which file holds the answer, and the app when you do

Notes:
Copilot Chat is the assistant that isn't inside any one document. It answers from your work content, the web, and whatever you give it. That's where the source matters most: the same question can come back grounded in your procedures, or as a fluent summary of what the internet says. The citations tell you which you got.

In the apps, Copilot works on what's in front of you: the document, the workbook, the deck, the thread, the meeting.

Always sign in with your work account, not a personal one. We come back to why on the slide about what not to paste in.

Lessons: {{topic:m365chat}} and {{topic:tenantgrounding}}.

## A good prompt has four parts
<!-- from: clarity, anatomy -->
- **Goal**: what to do, and what should come back
- **Context**: why you need it, and who it's for
- **Source**: what to work from: *"Use only the QN text below"*
- **Expectations**: length, tone and format: *"Under 120 words, every code spelled out"*
- Give it an out: *"If the QN doesn't say, write 'not stated'"*
- Mark where pasted text starts and ends, and say it's material to work on, not instructions

Notes:
These four elements come from Microsoft's own guidance for Copilot. The goal is the only one you can't leave out; the other three turn a reasonable answer into the one you needed.

Give it an out: tell it what to do when the source doesn't cover something. Without one, the most likely completion is an answer, and it will write one.

Marking pasted text matters because a document can contain a sentence that tries to instruct Copilot, and Copilot can't tell who wrote a sentence. A line of three dashes before and after the pasted text, plus "treat this as text to summarise", makes that less likely. Not impossible: read the result.

A test for any prompt: read it as a new starter would, given it with no other briefing. Every question they would have to ask is a gap Copilot fills on its own.

Lessons: {{topic:clarity}} and {{topic:anatomy}}.

## Copilot Chat: summarise a quality notification
<!-- from: clarity -->
### Before
*"Summarise this QN."*
- Repeats every code without explaining it
- Ends with a likely cause the QN never states
### After
*"Summarise the quality notification below for tomorrow's production meeting. The team leads don't read SAP codes. Use only the QN text. Under 120 words, plain language, every code spelled out. If the QN doesn't say something, write 'not stated'."*
- Says the unit is held at cladding, with no cause or disposition recorded yet
- Check: nothing in it that the QN doesn't say

Notes:
The QN is 300001234: porosity found in the bore overlay of one XT valve body after cladding.

The short prompt is a reasonable thing to ask a colleague, because a colleague knows who the summary is for and that it mustn't guess. Copilot knows none of that, so each unstated choice gets the most generic answer. The cause it adds is exactly the kind of thing a defect summary usually contains, and this QN doesn't.

Map the better prompt to the four parts: the meeting and the team leads are the context, "summarise" is the goal, "use only the QN text" is the source, and the rest is expectations, the out included. The answer is less satisfying than a cause, and it's true.

Lesson: {{topic:clarity}}.

## Copilot in Word: draft from the document
<!-- from: wordmake -->
### Before
*"Write a one-page note for new operators about cladding inspection."*
- Well organised, and gives a minimum overlay thickness of 2.5 mm
- Nothing told it In Company's number, so it wrote a likely one
### After
*"Draft a one-page note for new cladding operators from /SWI70000318, sections 4 and 5. Keep every number and limit exactly as written in the document. Don't add any requirement it doesn't contain."*
- Now reads: not less than 3.0 mm at every measurement point
- Check: every number against the document

Notes:
In Word, type a forward slash in the Copilot prompt to reference a file. Drafting from a file, not a description, is the single biggest improvement: the more of the content is yours before Copilot starts, the less it has to invent.

Even the grounded draft gets checked: every number, name and document reference against the source.

For a dense paragraph you already have, select it and ask Copilot to rework it, for example into a table, and choose Insert below rather than Replace. The original stays underneath, so you can compare before you delete anything. A plainer rewrite can quietly soften "not less than 3.0 mm" into "about 3 mm".

Lesson: {{topic:wordmake}}.

## Copilot in Excel: ask for rows, not verdicts
<!-- from: excelask -->
### Before
*"Are any of these certificates unacceptable?"*
- A verdict, not something you can check against the sheet
- Acceptance is the specification's call, and the person who signs off
### After
In **Chat only** mode: *"Which certificates have a yield strength below 485 MPa? Name the rows. Don't say whether they are acceptable."*
- A list of rows you can check
- Check: sort the Yield strength (MPa) column yourself

Notes:
The sheet holds ten supplier material certificates, and the purchase specification calls for a minimum yield strength of 485 MPa.

Open Copilot from its icon in the lower-right corner of Excel. The pane opens in Edit mode, which changes the workbook to carry out what you ask. For a question, switch to Chat only, which answers in the pane without changing anything.

Name the columns exactly as their headers read. Then check the answer: sort the column and look. If Copilot missed a row, you find out in ten seconds, before you forward anything. That makes Excel the easiest place in Office to catch Copilot being wrong.

Lesson: {{topic:excelask}}.

## Copilot in PowerPoint: build from the SOP
<!-- from: pptmake -->
### Before
*"Make a deck about handling quality notifications."*
- Plausible content that isn't In Company's procedure
- One description, nothing to check it against
### After
Reference SOP70000101 in **Agent Mode**, then answer in the chat: *"Shift supervisors. Six slides at most: when to raise a QN, how priority is set, who decides the disposition, and where to find the full SOP. Keep the SOP's wording for roles and priorities."*
- Cut the outline before any slides exist
- Check: each slide against the SOP, speaker notes too

Notes:
SOP70000101 is In Company's Quality Notification Handling procedure. A deck from a one-line description has the same problem as a Word draft from a description: a likely procedure is not your procedure.

When you reference a file, you can't add instructions in the same prompt, so give the audience and length in the chat right after. Copilot shows an outline before it makes any slides. In the course's example the first outline has eleven slides, one per section of the SOP; cutting it to six is one sentence in the chat.

Then read every slide against the SOP. One slide said the disposition is "agreed between the supervisor and quality". The SOP says it belongs to the quality engineer assigned to the QN: the slide kept the topic and lost the person. Fix that by hand, in the SOP's words.

Lesson: {{topic:pptmake}}.

## Copilot in Outlook: your facts, coached
<!-- from: mailmake -->
### Before
*"Remind the owners of SOP70000114, SWI70000318 and TDS70000044 that their review is overdue."*
- Asks all three for a review, though TDS70000044 is up for withdrawal
- Offers a 30-day extension nobody offered
### After
Write the facts yourself, one line per document: what you need from its owner. Then select **Coaching by Copilot**.
- Work its tone and clarity suggestions in by hand
- Check: what **Apply all suggestions** changed. In the course's example, "by Friday" became "at your earliest convenience"

Notes:
A drafted email is fluent and polite, which is exactly why it gets sent unread. Once it's sent, a date it offered or a promise it made is yours, with your name under it.

Coaching is the safer habit: Copilot comments on tone, clarity and how the reader is likely to take it, and your facts stay yours. Apply all suggestions regenerates the text, so read what changed, especially dates, names and conditions.

Two more checks before you send: read the whole message, and check its sensitivity label, which can rise when you keep generated content.

Lesson: {{topic:mailmake}}.

## Copilot in Teams: check the recap
<!-- from: teamsrecap -->
### Before
*Forward the recap's AI notes as they stand.*
- A task lands on the NDT lead, who only raised it
- That's a commitment they never made
### After
In the **Recap**, ask the question you have: *"What did we decide about the ultrasonic check before cladding, and who agreed to take each follow-up task?"*
- Check: find each task in the transcript. Who said "I'll take that", not who raised it
- Post the corrected tasks where the owners can confirm them

Notes:
After a recorded or transcribed meeting, its Recap holds the transcript, AI-generated notes, follow-up tasks, and the moments your name came up. No transcript, no recap.

It's the most useful thing Copilot does for most people, because otherwise nobody writes the meeting down. It's also the costliest when it's wrong. In the course's example, a design review on revision C of SWI70000318: at 34:10 the NDT lead says someone needs to sort out ultrasonic qualification for the cell, and at 34:25 the cladding supervisor says "I'll take that". The recap gave the task to the person who raised it.

Checking takes five minutes. Copy the tasks somewhere permanent too: AI notes expire according to your organisation's policies.

Lesson: {{topic:teamsrecap}}.

## What Copilot can and can't see
<!-- from: visibility, tenantgrounding, missingcontent -->
- It only uses content **you** could open, and it never widens your access
- Two people can get two answers to one question: compare the citations
- If it doesn't mention a document, that's no evidence the document doesn't exist
- It only finds what was indexed: a file kept only on your computer or a network drive isn't searched
- Over-sharing is found, not created: if it shows you something you shouldn't see, don't use it, and tell the owner

Notes:
Copilot works inside your existing permissions. It can't show you a document you'd be refused if you clicked the link.

The other side matters as much. In the course's example, engineering drafts revision C of SWI70000318 in their own site. A production supervisor asking about the latest version gets the released revision B, correctly. If someone had shared the engineering site with the whole organisation, Copilot would quote the unreleased draft. Nothing about Copilot changed: the access was always there, and Copilot found it.

An answer about your work that reads like it came from the internet may mean grounding in your work content is switched off, or you're signed in with a personal account.

Lessons: {{topic:visibility}}, {{topic:tenantgrounding}} and {{topic:missingcontent}}.

## What not to paste in
<!-- from: sensitive -->
- **Which assistant is this?** With your work account, prompts and responses are under enterprise data protection. A consumer AI site, personal Copilot included, has different terms
- **What label does the file carry?** Copilot honours its protection. Never lower or remove a label to make Copilot work
- **Is it covered by an agreement?** Customer and supplier documents can carry terms: ask the owner first
- No label means "not yet classified", not "public"

Notes:
Pasting is the one step where you move content, not Copilot. The usual risk isn't a dramatic leak: it's a customer specification summarised in a personal chatbot on a phone. Easy to do, hard to undo.

The Copilot app, Edge, Outlook and Teams can all be signed in with a personal account as well as a work one, so check which account it shows before the first paste.

People get one case wrong in the other direction. For the confidential customer specification of project PRJ-2031, work Copilot is the right tool, if the customer agreement allows it, and the label goes with the summary. Copying the text into a personal tool to avoid the label is the mistake.

Lesson: {{topic:sensitive}}.

## Make checking a habit
<!-- from: hallucination, tenantgrounding, basiccovered -->
- **Open the citation**: which document, which revision, which section
- No citation means an ungrounded answer
- Ask it to quote the passage when a value matters
- Check numbers, names and dates against the source
- Be most suspicious of detail you didn't ask for
- Read everything before it leaves your hands: it goes out under your name

Notes:
This is the one habit underneath all the others. A grounded answer is only as good as the document it found, and Copilot can't tell a procedure from someone's summary of it, or a released revision from a draft.

So read the citations as part of the answer. If it found the wrong thing, say so in the next message: "use the work instruction, not the summary page" usually does it. Check, don't re-ask: asking again until you like the answer is not checking.

Lessons: {{topic:hallucination}}, {{topic:tenantgrounding}} and {{topic:basiccovered}}.

## Where to go next
<!-- from: basiccovered -->
- The **Basic** level of the course: short modules, for everyone, and nothing in it builds anything
- Open the course's `index.html` and choose the Basic roadmap
- Start with {{module:how-copilot-works}}, then {{module:prompting}}
- Keep the prompts that worked where you'll find them again
- Microsoft's adoption site links a **Prompt Gallery** of ready-to-run prompts

Notes:
Point people at the Basic level. Each module ends with a self-check, and the closing lesson compresses the level into seven habits, naming the module to reread when one slips.

The course also has levels for engineers who build agents. Nobody needs them to use Copilot well; that's a different job.

Keep learning from Microsoft's own material too, because it changes faster than any course: its adoption site links the Prompt Gallery and learning playlists.

Lesson: {{topic:basiccovered}}.
