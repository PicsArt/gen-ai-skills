# A run's reference images

Every video call carries its references in `imageUrls` only, and no other image parameter is set:
an exact frame passed on its own shuts the references out, and a frame shows only the people in it.

## What a run carries

- **Every person who appears at any point in the run**, even one not in its first frame: their
  identity view and their wardrobe view. A person carried by words alone is drawn from the model's
  habits. Add a profile, back or state view only where a shot needs it. A photographed person's
  supplied originals from `identityReferences` stay in every shot's actual `imageUrls`,
  untouched; generated views follow them. Check each later run and replacement too, not only
  the first character compile. A start frame or generated sheet never stands in for an original.
- **Every prop the film gave a plate**, as its own image, named by number where it appears. Every
  object is named once, in one place: a flask on her strap and in her hand in one prompt is two
  flasks.
- **The place**, when it has place pictures (a place in 2 or more runs, or whose scene cuts between
  walls, with or without an animatic, `references/scene-pictures.md`): its wide and its map, on every
  run in that place. An edit that reveals more of the setting than the clip showed adds them too. A
  place in one run without them is its descriptor in the prompt, or a photo of it the user brought.
- **The scene picture**, as `START FRAME`, on the scene's first run only, when the film has an animatic.
- **An approved still or a carried frame**, as `FRAME REFERENCE for shot N`, only for the cut that
  uses it.

Each entry is a single view of one thing. Never a sheet, a composite or a contact sheet.

## The header

The prompt's header names every image by number and role, once, in the order of `imageUrls`:
`IMAGE 1 — START FRAME`, `IDENTITY @cal`, `WARDROBE @cal`, `PROP: the wrench`, `SCENE PICTURE`,
`SPACE map`, `SPACE wide`. After the header, people are called by name, never re-described. The
compiler writes the header from `images`; record the ordered list and the roles, since every shot's
references are numbers into it. Label the scene's opening image `START FRAME` (a scene picture
with an animatic, or the last frame of the take a run continues), the location wide `SPACE wide`,
and the map `SPACE map`. When a run has a START FRAME, it carries composition and scene appearance,
and every shot matches its visual appearance; a run without one (no animatic, a scene's first run)
names none, and the compiler leaves the START FRAME lines out: the wide and the cast's views carry
the appearance. Follow the specified video camera movement and focus behaviour.
The wide carries location appearance and geography; the map carries geometry only, never a visual
style or a frame to reproduce. Pass the same locked `look` as the place pictures so camera texture,
colour and rendering continue through the video. Appearance-only restrictions apply to identity,
wardrobe and prop views, not to the approved scene frame or location wide.

## Budget

Read the model's image count and size limits with `picsart_model_params`, and check the set with
`picsart_preflight`: it measures every picture and refuses one under the floor, with the fix. Only
when a measured limit binds, in this order:

1. drop an optional still;
2. drop the wide, only if the map stays and no cut opens wider;
3. re-encode a PNG view as JPEG, same pixels;
4. last, a smaller copy of a view, never softening an identity view past what holds a face.

**Never drop supplied originals, the map, an identity view or a wardrobe view** to fit. A smaller copy of a view becomes
that view for every run after it (film-cast-design).

## Frames from a take

A frame used as a reference is exported at the take's native size with `picsart_scene_export`
(`mediaType: "png"`, `startTime`, `technical: true`) and probed. A contact-sheet thumbnail is for choosing a frame,
never for sending one.
