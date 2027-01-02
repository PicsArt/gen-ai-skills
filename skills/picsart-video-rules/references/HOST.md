# How each interaction runs in ChatGPT and Codex

How this host performs the five interactions in `picsart-video-rules`.

| Interaction | How |
|---|---|
| **ASK** | One question per message unless picsart-video-rules allows two, 2–4 options each, the recommended one first, each with a short line on what it changes. A choice of several items (which shorts, which steps) is a numbered list the user answers with numbers. A question for words (a message, a hook) is plain text. Ask in this order: `picsart_ask` for any closed choice, a multi-select included (look it up as picsart-video-rules says before deciding it is absent), so the user taps an option, and do not also write them out as a list (takes a generation just made are never asked while its card offers the pick, picsart-video-rules rule 4; when it cannot, ask as here); a Picsart board, when the step names one, never replaced by a list; the host's own choice tool where it offers one (in Codex, `request_user_input`, which works only in Plan mode); only where all fail, the options numbered in one message, which the user answers with a number or in their own words |
| **REVIEW** | The scene editor board the use case names. ChatGPT draws it in the conversation. How the decision comes back and the fallback are below |
| **SHOW** | The file itself, with one line on what it is, never only a link. A version built but not shown is not delivered; describing it is not showing it. Every export made for the user (a review's draft preview, the delivery) ends with the file shown plus one line on what changed since the version they last saw, except a draft that opens cold, which gets only the line REVIEW gives it until the user has replied; an export made only for your own checks (frames, a cold watch's draft) waits for its review. Its https URL is the result's `downloadUrl` where it has one, otherwise its plain `url`. In ChatGPT, the result card a generation or an export draws is the player: point to it. In Codex, or where no card is drawn, the result's https URL as a Markdown link on its own line. Never name a path on your own machine, not even beside the link |
| **SPEND** | A plain question in chat, never `picsart_ask` or a choice tool (ChatGPT takes no answer an app sends for the user as consent to spend, and asks again after a panel yes; the one exception is a step that names `picsart_model_confirm_run`, whose Generate button starts the run itself; on the Sketchboard, though, the button with the price is the user's yes for that one order, which the board places itself: never quote it, ask for it or generate it in chat), whose question itself carries the quote: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), with its options numbered in the same message. Its options, the same on every question surface: for a quote in credits, "Yes, go ahead", "Yes, up to N credits for this stage" and "No"; for a quote in US dollars, or none, "Yes, go ahead" and "No" alone, and no credit spend limit covers it. The user's typed yes (the option's words or number) is the yes, and a model option picked with its price, or with its charge said to be unknown until it runs, approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. ChatGPT may also show its own confirmation before a tool runs. That is not the user's yes to the credits: quote and ask first, every time, unless a spend limit the user stated covers the call (picsart-video-rules, SPEND rule 3; a limit you proposed is extended by asking, never treated as the end of the task) |
| **DELIVER** | `picsart_scene_export`, then SHOW the file as above |

**The credit offer.** Once per project (once per conversation outside a use case), the first SPEND for
a video is the credit offer, as the use case's model step says. Its question names
the best model with its price and the cheaper ones beside it, said like a person; each option is a model with
its price, the recommended one first, and the last is "No", asked in chat as SPEND says. The typed pick is the yes to that model's quote.

**A budget you proposed is a working budget, not the user's ceiling.** When the user picks the "Yes, up to N credits" option, N is your estimate of the stage total (the cast, the takes, the matte), never the whole job; they agreed to it, they did not cap the work at it. Running out of it never ends the stage. Before the call that would cross it, ask to extend it in chat as SPEND says, with the quote in the question, from the quotes and running total in this conversation (no file is needed): what is spent of it, what is left to do and what it costs ("The 20 are spent. Two more takes need about 10. Extend to 30?"), with "Yes, extend to M credits" (M covering the rest of the stage) / "Finish within the N" / "Stop here". The extension runs as the first did. **A cap the user set in their own words is firm** ("at most 20", "no more than 20", "my limit is 20"; a number that may be either is a cap): before the call that would cross it, ask in chat as SPEND says, even when nothing fits inside it: what fits inside it first ("2 images for 80, within your 100"), or "Stop here" first when nothing does, raising it only as a later option when the task cannot finish within it, once, never again after a no.

## What a board sends back

The scene editor and the other Picsart boards send the user's decision in one of two ways:

- **as widget context the host attaches to the turn.** When the user's message announces a
  decision ("sent it back", "approved", "here are my notes"), read the attached context before
  you reply and act on it;
- **as a user message the board posts itself**: a headline, a fenced JSON block and one
  instruction line. That message is the decision.

There is no tool to call for it here. Never ask the user to repeat, re-click, describe or paste a
decision. Only if neither the turn's context nor the message carries it, say so in one line and
ASK the one thing you need, with the options the board offered. A board's first tool result, and
anything the user has not sent, is a preview, never an approval.

## Picsart in the sidebar

The user opens Picsart from the sidebar or from a tab in the conversation. It is their home in
Picsart: recent files and a tool library, their Picsart Drive, creating with AI models, and the
the film setup board. What they open or pick there arrives with their next message as
context; use it as it arrives. A board they start there (film setup, model choice) sends its decision to the conversation exactly as when you open it.

On desktop the user can @-mention a Drive asset in the composer. A mentioned asset comes with the
message; use its URL exactly as it came, as picsart-video-rules's Asset URLs say. Never ask for a link to an
asset the user already mentioned.

## Looking at an image

To see an image, or what a video shows, call `picsart_scene_contact_sheet`. It is free, and its
result shows you the frames as one sheet image. An image: `media` set to its URL. A video, or a part
of it: `media` set to its URL, with `times` set to the seconds you need, at most 8 per call. If no
picture reaches you (`sheet` is null, or the host does not show it), say that you did not look, show
the image as the tool returns it, and let the user's review stand in for your check, as
`picsart-video-rules` says.
A slow sheet may reply with a job receipt instead of frames; that is not a missing picture. Give the receipt's
`job` verbatim to the tool its `tools.jobStatus` names (`picsart_job_status`), with the longest `waitSeconds`
it takes, and check again until it reports the result. The finished reply carries the sheet image, with the
sheet data under `result`.
Look at frames through the sheet, never by opening their URLs; for a closer look, call the sheet again
with one moment in `times` and `resolution` set to the scene's `composition.width` and `composition.height`
to show it larger. The preview is capped: a check needing native pixels, such as small placement or
edge detail, stays unchecked; name it as unchecked.

## When a board does not show

Codex may not draw the boards. If the scene editor board errors twice, or the user says they cannot see
it:

1. export a preview of the scene with `picsart_scene_export` and SHOW it as above;
2. show the frames from `picsart_scene_contact_sheet` at the moments the use case checks;
3. ASK what to change, with the questions the use case's REVIEW line names as options, for
   example "The pacing" / "The words" / "The look" / "Ship it as it is". "Ship it as it is" is the
   approval.

A preview exported here is a draft. Export the approved version again to DELIVER.

If another board errors twice, or the user cannot see it, carry its decision in text: show what it
would have shown (the pictures as links, the shot list as a table, the candidates with their
trade-offs), then ASK with the board's own choices. The gate still holds; only the surface changes.

## The critics and the challenger

This host runs no agents. Run each critic and the challenger as its own isolated worker where you
can, its instructions the whole text of its brief in the quality-review skill (`references/agent-<name>.md`)
and the "Looking at an image" section above:
the six critics all at once, each returning only its JSON note. Inline otherwise, as the quality-review
skill says.

## When the upload is not drawn

If the user says they cannot see the upload, ask for a link to the file, the name of a file in
their Picsart Drive, or an @-mention of it, and bring it in as picsart-video-rules's Asset URLs say. A file
that is only on their computer can come in only through the upload; say so plainly.

## A task on a schedule

For a step that sets something to run once a day or every few hours. What a run may do is in that step; this is
how ChatGPT runs it.

- The user can ask in a conversation for a scheduled task; on the web their tasks are also
  under Scheduled. Create it when the step says to, with the step's instructions as the task.
- A task can use the apps connected to the account, where the app is supported in scheduled
  tasks.
- An action that changes external data may need the user's approval, and the task then pauses
  until they review it. So say once, before you create the task, that a run which changes
  something may wait for their OK.
- On the Free plan a task runs once a day at most; on paid plans up to once an hour. When the
  step's interval is closer than the plan allows, say so and ask, as the step says.
- Active tasks are limited by plan: 3 on Free and Go, 5 on Plus, 10 on Business and Edu, 15 on
  Pro and Enterprise. Say so when that limit keeps a task from being added.
- To change or stop a task, change or remove that task. Never create a second one for the same
  job.
- Where no scheduled task is offered, this app cannot run a task on a schedule: say so, as the
  step says.
