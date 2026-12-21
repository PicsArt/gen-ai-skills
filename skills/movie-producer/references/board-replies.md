# What each board sends back

How a decision reaches you depends on the host; picsart-video-rules's `references/HOST.md` says how. This file says what each
one holds and what to do with it. A board's first tool result is what the board will show, never
the user's decision. Nothing is decided by silence: a board that needs a verdict on every item
blocks its own send until it has one.

## The look: `film_setup_feedback`

| Field | Use |
|---|---|
| `verdict` | Always `locked`. The look is locked |
| `selections` | The console's picks as preset ids: `genre`, `tone`, `palette`, `ratio`, `duration` (whole seconds, as a string), `camera`, `lens`. `palette` is always `auto`: the console has no palette, and each shot picks its own. An asset prefix needs at least one real look decision (a tone, custom tone, camera, palette or scheme other than auto), so the `camera` pick must go in `look.camera` on a reference call. `lens` is a lens family, never a focal length. A `custom` genre or tone comes with `customGenre` / `customTone`, the user's own words. At compile time a custom genre goes as `look.customGenre` with no `look.genre`; a custom tone keeps `look.tone: "custom"` beside `look.customTone` |
| `selections.scheme`, `selections.hue` | Present when the user chose a colour scheme; absent means Auto, and the style line carries no colour. Pass them as `look.scheme` and `look.hue` on every `picsart_film_compile_prompt` call of this world, the cast's reference kinds included |
| `stylePrefix` | Store it verbatim. Never reword or rebuild it |
| `summary` | The console's one line; quote it back if you say anything |

The frame and the runtime in `selections` are the film's: every model pick and every run is made
against them.

## The model: `model_choice_feedback`

| Field | Use |
|---|---|
| `chosen` | `{ id, name }`, the model for the film |
| `comment` | Optional. A note about what happens is a story note: rewrite the story, show it, and open the model board again. A note about the model is answered on the model |

## The shot list: `shotlist_board_feedback`

| Field | Use |
|---|---|
| `verdict` | Always `approved` |
| `scope` | The scene ids the approval covers: exactly these |
| `scenes[]` | Per scene, the FINAL list in the user's order: `order` (live shot ids), `cut`, `reordered`, and `shots[]` |
| `shots[]` | Each shot whole: `id`, `action`, `line`, `feels`, `tags`, `values` (every decision, resolved), `genSec`, `recap`, and `cut`, `added` or `edited` when the user did that |
| `runs[]` | The grouping the user approved: `index`, `shots` (`sceneId:shotId`), `scenes`, `cutSec`, `genSec` (what to ask the model for), `overCeiling`, and `id` and `join` only while the run is still the one you planned |

- **Replace, never merge.** The board's list is the list. What the board does not carry
  (references, prompt versions, trims) stays attached by shot id.
- A shot marked `cut` is generated for nothing. A shot marked `added` has no design of yours yet:
  design it from its card.
- A run with no `id` has an edge the user made: its old join sentence describes a cut that is no
  longer there, so write a new one before the run is compiled.
- `overCeiling` means the run cannot be generated as one video. Say so, and propose the split.
- An `action` or `line` that changed what happens is a story note: rewrite the paragraph first.

## Pictures: no board

Cast, prop and place pictures have no approval board and no reply to read. You look at each one, and
what happens next depends on your check and on what the user says in a message.

| What happened | Use |
|---|---|
| a picture passed your check | It is approved: cut its views and save it with `picsart_asset_save`, `status: "locked"` |
| a picture failed your check, or the user said no to it | First save that version with `picsart_asset_save`, `status: "rejected"`, and add its tag and file to `rejectedAssets[]`. Then regenerate THAT asset with the note folded into its own prompt, and change nothing else |
| a general note from the user | Applies to every picture it concerns; fold it into each change |

Every new save above includes `identityReferences`: the user's original photo URLs, or `[]` for
all-generated views. An update or rejection carries that version's saved provenance unchanged.

A replacement is a new `sheetVersion` (`"v2"`). Never show a rejected sheet or use any view
or panel from it as a reference. One rejected view rejects the whole sheet unless the user explicitly
said otherwise. Keep the user's original photos as the identity references for replacements.
A change is a new generation: its own SPEND.

## Renders: `render_monitor_feedback`

Put in the widget context by the batch's own card when every job of the call has finished. It is
not a chat message (on Claude, one chat turn for the batch): read it on the user's next message. Match each row, `done` or
`failed`, to its run or asset by its `jobId`, against the `id` of the `job` each call returned.
Only a row without a `jobId` is matched by the `label` you gave it.

Where the widget context cannot be read, the same report comes in the chat turn as plain lines, not
JSON, one row a line with the same fields: `- "<label>" (<model>, <mediaType>, technical): <url> (job <jobId>)`
for a finished take (several outputs numbered under it, each with `saved in Drive: <driveUrl>` or
`not saved in Drive` when the card filed them), and `- "<label>" (<model>) (job <jobId>): failed: <error>`
for a failed one, `failed (askFirst)` when it must not be made again without the user. The label is
the text between the first quotes, as you gave it; the take's URL and job id are the ones after the
quotes, never ones inside them, and a failed take's job id is the one before `failed`, never one in
its error. Read them as the fields below. A report still comes as JSON when it has an `unchecked`
row, a structured result, or a title, label or URL that cannot be put on one line as it is.

| Field | Use |
|---|---|
| `done[]` | `{ label, model, url, jobId }` per finished job, with `urls` too when it made several. With `filedIn` set the card already saved them into the call's folder: use each `driveUrl` (`driveUrls` for several outputs) and make no `picsart_drive_upload` for them; save only an output it did not file (a take with neither field, or a URL under `unsavedUrls`), with one `picsart_drive_upload` (picsart-video-rules's SPEND rule 4). Log each and look at it in this turn. A take waits for the user's verdict on the cut; a cast, prop or place picture that passes your check needs none |
| `failed[]` | `{ label, model, error, jobId }`. Regenerate only these, each under a SPEND of its own, after reading the error |
| `unchecked[]` | `{ label, model, job, jobId }`: jobs the card couldn't check, which may have finished. Follow SPEND rule 4 of the `picsart-video-rules` skill for them, never regenerate them |

## Footage: the scene editor

Its reply is picsart-video-rules's REVIEW: `approved`, or `needs_changes` with `edited`, `documentUrl`,
`comments` and `timelineComments`. For a film:

- **Trims and splits the user made are theirs.** Record each as a user trim on its shot; nothing
  automatic ever moves one.
- A comment on a take is a note to route: an edit, an extend or a re-roll (film-shot-generation).
- A comment on a seam is a join to diagnose before anything is bought (film-cutting).
- A comparison opened to choose between repair candidates is not the film: its reply picks a
  candidate and is never applied to the cut as an edit.
