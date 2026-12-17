## TL;DR

In Teams, what Copilot can do depends on a setting somebody else chose. It works during a meeting without
a transcript, but asking about it **afterwards** needs one, and that's the organiser's choice. So two
meetings on one day can give a full recap and nothing. A transcript can also mishear, and everything
built on it inherits the error.

## Why it matters

People assume Copilot remembers every meeting. It remembers only the transcribed ones, and the
morning after is a bad time to find out.

## How it works

### The organiser's setting

<!-- verified tenant=2026-10 -->
The organiser sets **Allow Copilot and Facilitator** under **Online meeting options** > **Copilot and
other AI**. There are three choices:

| Setting | During the meeting | After it |
|---|---|---|
| **During and after the meeting** | Copilot starts when transcription starts | Ask about it, and see the recap |
| **Only during the meeting** | Copilot works without a transcript | *"Speech-to-text data that wasn't transcribed and interactions with Copilot will no longer be available"* |
| **Off** | No Copilot. Recording and transcription are off too | Nothing |
<!-- /verified -->

Microsoft's FAQ: *"After the meeting, Copilot will answer questions using the most recent available
transcript. If there is no transcript available, Copilot will only be available for the meeting chat."*
If someone starts transcribing partway through, Copilot covers only the transcribed part.

### Who can start a transcript

<!-- verified tenant=2026-10 -->
In the meeting, **More actions** > **Record and transcribe** > **Start transcription**, then confirm
the spoken language. Recording starts transcription automatically. Who may do it is a meeting option
the organiser sets: organisers and co-organisers, presenters as well, or no one.
<!-- /verified -->

So if a meeting matters, ask the organiser beforehand, or decide before people join if it's yours.

### Other meetings and other content

- **Meetings outside In Company.** Microsoft: *"Copilot won't work in meetings that are hosted outside
  the participant's organization."*
- **Shared content.** In chats, Copilot can't read images, Loop components or shared files
  ({{topic:teamsask}}).
- **Languages.** Microsoft lists English, Spanish, Japanese, French, German, Portuguese, Italian and
  Simplified Chinese.

### When the transcript is wrong

Copilot names people by *"the first string in the attendee's display name"*. Two attendees with the
same first name look the same. People can also hide their identity in transcripts.

<!-- verified tenant=2026-10 -->
Microsoft's pages don't say how well transcription handles document and part numbers, names, or two
people talking at once.
<!-- /verified -->

Assume it can get them wrong: the recap repeats what the transcript misheard.

## In practice at In Company

Two meetings on one day, both about revision C of `SWI70000318`.

**The morning design review** is set to *During and after the meeting* and transcribed. The quality
engineer checks the recap's tasks ({{topic:teamsrecap}}) and asks what was decided about section 5.

**The afternoon call with the cladding cell** was set up by someone else, with Copilot *Only during
the meeting*. The engineer used Copilot to catch up after joining late. The next
morning, asking what the cell agreed about the queue of XT bores gets nothing: with no transcript,
Copilot has only the meeting chat. The engineer posts what they remember there and asks the cell to
correct it.

Back in the morning recap, one line reads *"Revision C of SWI70000381 to be released after
qualification."* The transcript misheard *318* as *381*, and the recap repeated it. There is no
`SWI70000381`. The engineer corrects the number before the notes go anywhere.

## Using it well

- **Decide on transcription before the meeting**, or ask the organiser to.
- **Write your own notes** when a meeting isn't transcribed.
- **Check document numbers and names** in a recap.
- **Watch for shared first names** in tasks and answers.

## Prompts to try

**A misheard number.** *Start from:* the **Recap** tab of a transcribed meeting.

```text
List every document, ECN and part number mentioned in this meeting, with the time each was said.
```

*Check:* each number against the Controlled Documents library. A number that isn't there, like
`SWI70000381`, was misheard.

**No transcript afterwards.** *Start from:* Copilot during a meeting set to *Only during the meeting*.

```text
Summarise what has been agreed so far about the queue of XT bores, and who is doing what.
```

*Check:* paste it into the meeting chat before it ends, and ask the cell to correct it.

**Before and after: half a transcript.** *Start from:* the chat of a meeting transcribed from partway
through.

```text
What was decided in this meeting?
```

*What came back:* the second half's decisions, as if they were the whole meeting's. *Improved:*

```text
When does the transcript start? List what was decided after that, with times.
```

*Check:* fill in the first half yourself.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| Copilot knows nothing about yesterday's meeting | It was set to *Only during the meeting*, or not transcribed | Write notes; transcribe next time |
| Copilot covers only the second half | Transcription started partway through | Fill in the first half yourself |
| No Copilot in a supplier's meeting | It's hosted outside your organisation | Take your own notes |
| A wrong document number in the recap | The transcript misheard it | Check identifiers against the source |
| A task under the wrong person | Two attendees share a first name | Check the transcript's speaker |

## Key terms

**Organiser**: the person who scheduled the meeting and controls its options.

**Meeting options**: the settings for one meeting, Copilot and transcription included.

**Live transcription**: Teams turning speech into text, with names and timestamps, as the meeting runs.
