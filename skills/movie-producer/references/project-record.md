# The project record

One record per film. Write it whole at every milestone, never as a diff. It is read back, never
remembered: "locked" is true when the asset's row says so, not when you recall saving it.

## Contents

- The record (below)
- Where the record is kept
- Why the awkward fields
- Resuming older films

```json
{
  "film": "the-garage",
  "workflowVersion": 2,
  "revision": 7,
  "stage": 6,
  "brief": {
    "logline": "Two brothers split over a garage neither can afford to lose.",
    "world": "<three sentences>",
    "people": { "@cal": "owes, and hides it", "@tobin": "holds the deed, keeps working" },
    "decisions": [{ "what": "hard cuts only", "why": "the film is about abruptness" }]
  },
  "drive": { "project": "<uid>", "library": "<uid>", "assets": "<uid>", "shots": "<uid>", "exports": "<uid>",
    "scenes": { "sc01": "<uid>", "sc02": "<uid>" } },
  "look": {
    "stylePrefix": "<verbatim from film_setup_feedback>",
    "selections": { "genre": "drama", "tone": "auto", "palette": "auto", "ratio": "169", "duration": "90", "camera": "35mm", "lens": "ana" },
    "scheme": null, "hue": null,
    "palette": "<with a scheme: its colours, each named with what carries it; null with scheme Auto>",
    "accentBelongsTo": "<the one thing that owns the accent colour>"
  },
  "story": {
    "who": "…", "where": "…", "wants": "…", "against": "…", "happens": ["…", "…", "…"],
    "peak": "…", "ends": "…", "says": "…", "fixed": ["…"], "genre": "drama",
    "scenes": [{ "id": "sc01", "text": "<the scene paragraph the user approved>", "sec": 40 }]
  },
  "model": {
    "video": "<the id model_choice_feedback returned>",
    "ceilingSec": 0,
    "edit": "<its edit sibling>", "extend": "<its extend sibling>",
    "pictures": "<the image model, chosen once for the film>"
  },
  "assets": [
    { "tag": "@cal", "type": "character", "source": "generated", "version": "v1", "status": "locked",
      "assetId": "<picsart_asset_save result>", "identityReferences": [],
      "descriptor": [{ "line": "face", "text": "…" }],
      "voice": "<verbatim, frozen once saved>",
      "sheet": "<url>", "grid": "<as declared>",
      "views": [{ "id": "identity", "box": [0, 0, 0, 0], "delivered": [0, 0], "url": "<url>" }],
      "scenes": ["sc01", "sc02"],
      "blocking": { "asOf": "sc01", "left": "frame-right, walking away from the bench", "exit": "frame-right" } }
  ],
  "rejectedAssets": [
    { "tag": "@cal", "version": "v0", "fileUid": "<rejected file uid>", "url": "<rejected sheet URL>",
      "views": ["<every extracted view/panel URL>"], "reason": "profile is not ok", "exception": null }
  ],
  "scenes": [
    { "id": "sc01", "slug": "INT. GARAGE — NIGHT", "status": "selects-complete",
      "geography": "<the one line pasted into every prompt of the scene>",
      "pictures": { "wide": "<url>", "scene": "<url>", "map": "<url>" },
      "shots": [
        { "id": "1A", "status": "final", "run": "r1", "values": { }, "refs": [1, 2, 3],
          "trim": { "in": 0.4, "out": 5.1 }, "trimSource": "user" }
      ] }
  ],
  "runs": [
    { "id": "r1", "shots": ["sc01:1A", "sc01:1B"], "scenes": ["sc01"], "genSec": 0,
      "join": "ends as Cal's hand closes on the wrench; r2 opens on the wrench from close in",
      "cutTimes": [5, 13], "cutTimesActual": [5.2, 12.8],
      "refs": ["<url>", "<url>"], "refRoles": ["START FRAME", "IDENTITY @cal"],
      "promptVersion": "v3", "promptToken": "<from the compiler>",
      "takes": [{ "job": { "workflow": "…", "id": "…" }, "url": "<url>", "verdict": "accepted" }],
      "file": { "uid": "<Drive uid>", "name": "1A-1B.mp4", "folder": "sc01" },
      "pieces": [{ "url": "<url>", "from": 0, "to": 28, "call": "run" }] }
  ],
  "spend": [{ "what": "r1 take 1", "quoted": 0, "yes": true, "job": { "workflow": "…", "id": "…" } }],
  "gates": { "2": "passed", "3": "passed", "4": "passed", "5": "passed", "6": null },
  "overrides": [{ "gate": "5", "line": "…", "why": "the user asked to shoot sc02 first" }],
  "openDecisions": [],
  "blockedOn": null,
  "attempts": {},
  "mode": "film",
  "animaticChoice": null,
  "requestedPreview": null,
  "cut": { "sceneUrl": "<the url the save of cut.json returned>", "final": false },
  "disclosure": null
}
```

## Where the record is kept

In the film's Drive project, as the newest `film.json` in the project folder. Drive keeps a scene
document, so the record rides in one: a one-layer scene whose root `metadata.film` is the record.

```json
{
  "version": "1.0",
  "composition": { "width": 16, "height": 16, "fps": 1, "duration": 1 },
  "layers": [{ "id": "record", "start": 0, "duration": 1, "content": { "kind": "color", "color": "#000000ff" } }],
  "metadata": { "film": { "film": "the-garage", "revision": 7, "stage": 6 } }
}
```

- Save it with `picsart_drive_upload`: `scene` this document, `name: "film.json"`, `folderUid` the
  project folder (`drive.project`). Add 1 to `revision` on every save.
- Right before every save, read the project folder's newest `film.json` again with `picsart_drive_find`. One this
  chat neither read nor wrote was saved by another chat meanwhile, and it is now the record: read it, write into it
  every change this chat has not yet saved to Drive (this milestone's, and any earlier one whose save failed), and
  save that as the revision one above it. What the other chat saved (a paid
  job, an approved cut) is then never dropped.
- Read it with `picsart_scene_inspect`: `scene` the file's `url` from `picsart_drive_find`,
  `mode: "read"`, `path: "metadata/film"`, or one part of it (`metadata/film/runs`) when the whole is
  refused as too large. This document is never opened in the editor, exported or shown.
- Every URL in it is one a Drive save returned. A URL that is not filed yet stays out until its
  file is saved: the record's own save would otherwise copy that file into the project folder.
- The cut is its own document, `cut.json` in Exports, named by `cut.sceneUrl`.

## Why the awkward fields

- `stylePrefix`, `descriptor` and `voice` are **verbatim**. Consistency dies the day one is
  shortened. `look.selections` holds the preset ids the user chose.
- `look.palette` is written once the scheme is locked: the scheme's colours, each named with what
  carries it, and it goes into every place's descriptor. The scheme says how the hues relate, never
  what carries them, so `accentBelongsTo` is your design call: the one thing that owns the accent.
- `identityReferences` retains supplied original photo URLs across every scene and later shot.
  `[]` means an entirely generated identity; an absent field means legacy unknown provenance,
  which must be resolved from supplied media. Generated sheets and `views` supplement these
  originals; copy the originals into each relevant generation or plan item's `imageUrls`.
  Rejecting a generated sheet does not reject its source photos; every replacement retains them.
- `descriptor` is line-keyed, so a change is one line and a sheet redo changes one thing.
- `rejectedAssets[]` persists each rejected tag, version and file (uid and URL), every derived view
  or panel, the user's reason and any explicit exception. Save that version with
  `picsart_asset_save`, `status: "rejected"`, before regenerating, and mark its asset row
  `rejected`. Keep this list across replacements and resumed turns; check it before showing any
  picture or choosing any reference. No rejected sheet or part of it is shown or used again.
  One rejected view rejects the whole sheet unless the user explicitly said otherwise.
- `views[]` holds the box in sheet pixels and the delivered size, the first two numbers to read when
  a face drifts.
- `blocking` is the one piece of a person's state that crosses a scene: where they were left and
  which side of frame they went out. Wardrobe and damage are never here: a changed state is its own
  tag with its own view.
- `runs[]` is top level because a run spans scenes. Before quoting, recheck its packing against
  current model durations and reference limits; record any required short-run constraint or
  explicit user split. A prior grouping alone is not proof that the model capacity was used. `cutTimes` are the plan; `cutTimesActual` are
  where the take really cut: a check, never an edit point. `refs` are the ordered `imageUrls`,
  `refRoles` what the prompt called each one, and each shot's `refs` are indices into them.
- `runs[].scenes` lists **every** scene the run covers, and `runs[].file` the Drive file its take
  was filed as: its uid, its name and the scene whose folder holds it (the one the run starts in).
  This pair, never a folder's contents, says which scenes are shot: the folder of a run's second
  scene stays empty.
- `cut.sceneUrl` is the cut as last saved to Drive; `cut.final` turns true on the user's word.
- `revision` counts the saves to Drive; among several `film.json`, the highest is the record. A
  working folder's copy carries the same number, and counts only when its `film` and `drive.project`
  are the film's own: when it and the Drive copy differ, the higher one is the record and the other is brought up to it.
  Two chats can save from the same revision, so first carry over every `spend[]` entry and job handle that only the
  lower copy holds: a paid job is never lost to a higher number. Then each copy that
  differs from the settled record is rewritten. Drive is saved, as the next revision, when the working copy was newer
  (a save that failed earlier) or something was carried over, and never when it already holds the settled record: a
  resume that adds nothing uploads nothing, so it cannot put an older state on top.
- `pieces[]` are the files a run's picture comes from: the take, then any edit or extend that
  replaced or added seconds. A shot's `trim` is in its piece's seconds.
- `trimSource` is `user` or absent. Nothing automatic writes a trim.
- `spend[]` keeps every quote beside the yes and the job handle it bought, so a dropped call is
  checked on its handle and never paid twice.
- `scenes[].pictures` retains the wide and room map of a place in 2 or more runs or whose scene
  cuts between walls, with or without an animatic, and the opening scene picture only with one
  (`map` is null when no room map is needed); it is null for a place in one run. `geography` is the location line shared by the scene's prompts. These
  are stage 5's location references, independent of any storyboard or animatic.
- `mode` is `film`, or `ad` for an ad or short scripted video made in make-scripted-video: a resume of an `ad` record continues there and never opens the
  setup, model or shot-list boards. An absent `mode` is `film`.
- `animaticChoice` is `"animatic"`, `"straight"` or null: the user's answer to picsart-video-rules's
  SPEND rule 8 question for a film over 30 s where an animatic pays off. Null until asked (or never
  asked); once set, a resume never asks again.
- `requestedPreview` is null by default. An explicit user request (`by: "user"`), or the
  recommended animatic the user took for a film over 30 s (`by: "recommended"`), sets its `kind` to `storyboard` or
  `animatic`, with `status: "requested"` until its review is approved. Preserve an unfinished
  explicit request on resume; an old automatically required animatic is not one.
- `attempts` counts per tool and failure, so a one-retry rule is kept by bookkeeping, not memory.

Statuses: assets `draft → review → locked`, with `draft`, `review` or `locked` able to become
`rejected`. A rejected version cannot lock again; its replacement has a new version. Shots `planned → drafting → iterating → final`; a shot
changed after picture lock gets a new `promptVersion`, never an edit in place.


## Resuming older films

New records use `workflowVersion: 2` and nine stages. An absent version is the previous ten-stage
flow. Migrate once before changing its stage: keep 1–5; old 6 (storyboard/animatic) resumes at 6
(shooting) when the cast and location references are ready, otherwise at 5 for only the missing
references; old 7–10 become 6–9. Remap gate and override keys 7–10 the same way. Archive the old
stage-6 gate and overrides as `legacyStoryboardGate` and `legacyStoryboardOverrides`; never count
animatic approval as shooting completion. A previous stage-5 pass is checked for the location
references now owned by that stage before buying any video.

Keep every approved asset, scene picture, map, job handle, quote, accepted take, cut and user edit.
An existing `animatic`, per-scene `panels` or `voice` may stay as historical material, and approved
images can be reused as references. Preserve explicit shot exclusions and any user-approved held
images from the old `toVideo`/`keptAsPanel` decisions; do not regenerate them or reopen their approval.
Create a missing storyboard or animatic only on an explicit user request, or when the user takes the
recommended one for a film over 30 s (picsart-video-rules's SPEND rule 8), asked once and never again
after "Straight to video". Write
`workflowVersion: 2` after migrating, so a later resume cannot renumber the stages twice.
