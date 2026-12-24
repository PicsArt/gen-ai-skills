# Short commands for edit-footage

A message whose first word is exactly one of these names (with the slash, or bare as a label: "repost this to TikTok" is no command) asks for that job. Match the whole name: `/clips` is not `/clipper`. Work as `edit-footage` says, starting from the command's preset. Anything the user says wins over the preset; ask only for what is still missing.

## /reel

Cut your talking footage into one vertical short. The user gives: [your footage and the length you want]

Start from this preset: one vertical short that tells one story from the footage, its best moments in order.

## /highlight

A highlight reel: the best moments of your footage, back to back. The user gives: [your footage and the length you want]

Start from this preset: a highlight reel: the strongest moments back to back, ranked for a stranger's attention, with music under them when the footage has little speech.

## /montage

Join your clips and photos into one music-led short. The user gives: [your clips and photos]

Start from this preset: a montage: the user's clips and photos joined into one short, in their order when they gave one, with a music bed.

## /slideshow

Turn your photos into a titled vertical slideshow. The user gives: [your photos and a title]

Start from this preset: the slideshow job: a photo slideshow short, built from the photos as the photo-slideshow skill says, every photo moving and held to the music's beats, with a title when the user gives one.

## /lesson

Cut a lesson filmed to camera into a short, one step at a time. The user gives: [your lesson footage]

Start from this preset: the lesson job: a cold open on the finished look with a one-line hook, then the routine in order of application, each product held to the lens, no step cards, no music, 60-180 s, with the product list for the caption.

## /remix

Copy a reference reel's structure onto your script, never its content. The user gives: [reference] [script.md or topic]

Start from this preset: copy the reference's structure onto the user's script or topic, with the house style from the project record when there is one; a written beat-by-beat breakdown is parsed, and skips the paid read.

## /edit

Edit your footage into one finished video. The user gives: [your footage, and a brief if you have one]

Start from this preset: one finished video from the user's footage, run end to end from the record, the job picked from the footage and the brief: any of edit-footage's jobs, a reel or a remix included, when the footage and the brief call for it.

## /broll

Cut B-roll under a voice-over, brief to delivery. The user gives: [your footage, voice-over and brief]

Start from this preset: the broll-voiceover job: B-roll cut under the voice-over, run end to end from the record, with the music default of that job.

## /interview

Edit an interview with B-roll, brief to delivery. The user gives: [your footage and brief]

Start from this preset: the talking-broll job: the speaker's best takes with B-roll between and over their lines, run end to end from the record, no music.

## /effects-orbit

Words or cards circle around you, passing behind you. The user gives: [your video and the words]

Start from this preset: words or cards circle around the person, passing behind and in front of them. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built on `motionPreset:orbit_around`, as the motion-pattern-library skill says: a `half` `far` copy under a cut-out of the person and a `half` `near` copy over it, both circling one layer pinned to the head track as motion-tracking-from-video says, through the clip's framing, trim and speed: a head position at source time t goes at clip time (t - trim in) / speed. Where that cut-out is a paid generation (`picsart_generate`), quote it first.

## /effects-glass-widgets

See-through glass cards with your points pop up beside you. The user gives: [your video and what the cards say]

Start from this preset: see-through glass cards with the user's points pop up beside the person. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `scene://glass-widgets` template and the `frosted_glass` look.

## /effects-before-after

Show a before and an after, with a line sliding across. The user gives: [your video, and the before if you have one]

Start from this preset: a before and an after, with a line sliding across from one to the other. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://before-after-wipe` bootstrapped (`picsart_scene_apply_template`, `mode: "bootstrap"`, `width` and `height` the video's), both image assets set to the video, layers `before` and `after/image` trimmed to the shot and muted, and placed as a `scene_ref` over the whole video at the shot's start; the whole video keeps the sound. The shot is the part the user names, found from the words and the frames as the effects job finds a moment, with `picsart_media_segment_shots` only when it ends at a shot change; `wipeStart`, `wipeDuration` and `holdDuration` fit inside it (their defaults run 5 s). When both sides are the video, looks come from the user's words: warm and cold an `adjust` `temperature` of about 0.45 and -0.2 (halved for "slightly"), the first named the before; black-and-white against colour `black_white` on the before; raw against graded a `lut` on the after; none named, a `duotone` before; never the same look on both sides. `beforeLabel` and `afterLabel` name the looks (WARM, COLD); `dividerColor` white. A before the user gives replaces the before's asset, used as it is, with no look; a clip is trimmed in its own time (its first seconds, the shot's length). A before video is used only in the wipe, never cut into the video. "Only that part" is a cut of that range with the wipe on it.

## /effects-behind-me

Put text, a picture or a video behind you. The user gives: [your video and what goes behind you]

Start from this preset: the text, picture or video the user brings or names goes behind the person, over the background by their head and shoulders. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. It sits under a cut-out of the person, as the motion-pattern-library skill's "Anything behind the person" reference says; where that cut-out is a paid generation (`picsart_generate`), quote it first.

## /effects-chat-bubbles

Text messages pop up beside you as you tell the story. The user gives: [your video and the messages]

Start from this preset: text messages pop up one by one beside the person as they tell the story. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://chat-bubble-stack` brought in inline with its backdrop and scrim layers removed, so the video shows, drawn at its own size (`fit: "none"`) with every bubble on one side of the person, never over the face, each message on the words it matches; `scene://message-thread`, or `scene://ai-chat-exchange` for a chat with an assistant, only as a full-screen cutaway.

## /effects-notification

A phone notification drops in on the key word. The user gives: [your video and what the notification says]

Start from this preset: a phone notification drops in on the word it is about. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `scene://notification-banner` template above the head, or `scene://notification-stack` for several, its `background` clear and its cards low in the frame, under the face.

## /effects-checklist

Your steps tick off as you say them. The user gives: [your video, and the steps if you don't say them]

Start from this preset: the person's steps show as a checklist, each ticking off as they say it. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `scene://checklist-card` template over the lower body, never the face, its `stagger` set from the gaps between the spoken steps; `scene://notes-typing`, a typed note, only as a full-screen cutaway.

## /effects-counter

A number rolls up when you say it. The user gives: [your video, and the number if you don't say it]

Start from this preset: a number rolls up to the figure the person says, as they say it. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `scene://number-roll` template, `scene://stat-progress` for a share or a goal on a track, or `scene://money-count` for money with its `backgroundColor` clear. The number roll and the money count have no card, so they go in clear space by the head, in a colour that stands out from what is behind them.

## /effects-spotlight

Dims everything except what you point at. The user gives: [your video and what to point at]

Start from this preset: everything dims except what the person points at or talks about. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `spotlight` look on the video, `toX` and `toY` equal to `x` and `y` unless it moves on to a second thing; never the `circle_pointer` look, whose corner chip counts down the seconds.

## /effects-stamp

A red APPROVED stamp slams on as you say it. The user gives: [your video, and the word if not APPROVED]

Start from this preset: a rubber stamp of the word the person says, APPROVED unless they give another, slams onto the frame on that word. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as a small scene of the word in a double red frame, brought in as a `scene_ref` drawn at its own size (`fit: "none"`) with the `stomp` look, tilted over the chest, never the face, held a second or two, then faded.

## /effects-highlighter

A highlighter sweeps under the key phrase you say. The user gives: [your video and the phrase]

Start from this preset: the key phrase the person says shows in dark words with a yellow highlighter sweeping under them as they say it. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as a caption of that phrase alone with the `highlighter` decoration behind the line, as the caption-decorations skill says, set at the bottom of the frame with a `margin` of about 0.2, under the chin, never over the face.

## /effects-loading

Loading dots turn into a done check when you say it's done. The user gives: [your video, and the word if you don't say done]

Start from this preset: three loading dots in a dark pill turn into a done check as the person says it is done. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://ui-chat-typing` with `style: "dots"` until that word, then `scene://success-check` in the same place, both drawn at their own size (`fit: "none"`) on one dark pill over the chest, never the face.

## /effects-stat-card

A card with a donut chart fills to the share you say. The user gives: [your video, and the share if you don't say it]

Start from this preset: a card with a donut chart fills to the share the person says, the figure in its centre and a short label beside it. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://progress-ring` drawn at its own size (`fit: "none"`) on a light card low in the frame, never over the face; a number that is not a share is /effects-counter's.

## /effects-headlines

Pull back from you into a wall of your reel thumbnails. The user gives: [your video, and your thumbnails or headlines]

Start from this preset: the person's shot pulls back into a wall of their own reel thumbnails or headline cards, still playing in its tile, then cuts back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `scene://media-pullback` template at the frame's size over a solid backdrop, its hero cell the user's video trimmed to that moment; a headline is a text cell, never an invented title.

## /effects-blackout

The room goes dark on your cue and one word glows. The user gives: [your video, the cue and the word]

Start from this preset: on the cue ("kill the lights", or the word the user names) the room goes dark at once and one big glowing word shows in clear space, never over the face, until the lights come back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from an `adjust` effect on the video keyed in two frames to exposure -2, brightness -0.2 and saturation -0.6 and back, never darker, so the person stays visible; the word is a text layer with the `glow` effect.

## /effects-freeze

Freeze on a moment and label who or what is on screen. The user gives: [your video, the moment and the label]

Start from this preset: the picture freezes for about 2 s and a label with a drawn arrow names who or what is on screen, while the sound plays on. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as a still of the video at that moment (a second copy at `speed: 0`) under a short white flash, on a pause in the speech when there is one; the label a text layer on an opaque rounded rectangle in clear space, both scaled 0 to 1.1 to 1 over 0.3 s, its arrow from `scripts/effect_layers.py arrow` with `--until` the still's end, the tip just off the face; a second label in one video takes its own `--id`.

## /effects-timeline

An editing timeline of your clip burns through on screen. The user gives: [your video and when]

Start from this preset: an editing timeline of the user's own clip slides up over the lower frame and its playhead crosses it, each frame flaring and burning as it passes. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scripts/effect_layers.py timeline` over 3 to 5 s, its frames taken from the user's video, under the face.

## /effects-vertigo

A dolly zoom: you hold still while the room falls away. The user gives: [your video and the moment]

Start from this preset: a dolly zoom on the person: they keep their size while the room behind them falls away, over 1.5 to 2.5 s. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. A cut-out of the person, as the motion-pattern-library skill's "Anything behind the person" reference says, holds at 1.35 about the face while the video under it scales from 1.35 to 1 about the same point, then the cut-out returns to 1 before it ends; only on a shot where the person reaches the bottom of the frame with nothing in front of them, since a desk cuts the cut-out off. Where that cut-out is a paid generation, quote it first.

## /effects-punch-in

The shot snaps in close on the word you stress. The user gives: [your video, and the word if you don't say it]

Start from this preset: the shot snaps in close on the word the person stresses, holds to the end of that sentence, then cuts back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as keys on the video's own `scale`, from its framed scale (1 when shown whole, larger when reframed) to about 1.2 times that in 0.1 s on the word, its `anchor` the face's point in the video's own pixels and its `position` where that face sits in the frame now, so the framing holds and the face stays put, held, then back to the framed scale in one frame at the sentence's end; never so close that the head leaves the frame. Two or three in a video at most, never on back-to-back sentences.

## /effects-comment-reply

A comment you answer pops up as a reply sticker. The user gives: [your video, the comment and who wrote it]

Start from this preset: the comment the person answers shows as a reply sticker: a white card with `Reply to @name's comment` in small grey over the comment in dark. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://ui-card` drawn at its own size (`fit: "none"`), text only (`imageOpacity` 0, `textTop` about 66, `titleSize` about 30 in grey, `bodySize` about 44), about 700 by 200 on a 1080-wide frame, widened to fit the comment on its one line (about 22 px a character plus 96 for its padding) up to the frame's width less 80, a longer comment shortened with …, over the chest, never the face, from the start of the answer for 2 to 3 s; the comment and the handle are the user's, never invented.

## /effects-follow

A Follow button on your name gets tapped. The user gives: [your video, your name and handle]

Start from this preset: a profile chip with the person's name and handle slides up and its Follow button is tapped to Following, on the call to follow or at the end. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://follow-button` drawn at its own size (`fit: "none"`): its chip sits at (540, 1690) in the template, so that point is its `anchor`, placed about 70% down the frame, on the chest, never the face, above the app's caption area; starting at least 1.6 s before the video's end so the tap shows, `exitAt` the time left to the end; the name, handle and `followers` the user's, never invented, `followers` empty when not given; the avatar their picture when given, else their initials.

## /effects-camcorder

A camcorder REC frame with the date over your video. The user gives: [your video, and the date if not today's]

Start from this preset: a camcorder viewfinder over the whole video: a blinking REC dot, a battery, the date and a running counter. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `camcorder_hud` look on the video, its `timestamp` the date and time the user gives, else the recording's, else today's (`DEC 11 2026\n4:20 PM`), its `modeText` naming the video's shape (`SP · 9:16`); the `vcr` look instead for an old worn tape.

## /effects-now-playing

A now-playing music card slides in when the song starts. The user gives: [your video, the song and the artist]

Start from this preset: a music player card with the song's cover, title, artist and a moving progress bar slides in when the music starts. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://now-playing-card` drawn at its own size (`fit: "none"`) and scaled to about 0.55: its card is centred at (540, 990) in the template, so that point is its `anchor`, placed beside the person at chest height, never over the face, for about 3 s (`exitAt`); `progressFrom` 0 and `elapsedText` `0:00` at the song's start, `progressTo` the card's seconds over the song's (0 when its length is unknown), `totalText` its length when known, else both time labels empty; the title and artist the user's, never invented; the cover their picture, else a still of the video, never the template's own.

## /effects-breaking-news

A breaking-news ticker with your headline runs under you. The user gives: [your video and the headline]

Start from this preset: a TV news ticker runs across the lower frame: a LIVE label, the person's headline and short lines scrolling under it. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://news-ticker` drawn at its own size (`fit: "none"`), `panelWidth` the frame's width less about 80 px, within 640 to 1824 (the overlay scaled down on a frame under 720 wide), `messageWidth` about 520: its panel is centred at (960, 930) in the template, so that point is its `anchor`, placed about 70% down the frame, under the chin; the headline and lines the user's, else short ones from what the person says.

## /effects-month-labels

"A random day in January" and on, one month label per shot. The user gives: [your video or clips, and the months]

Start from this preset: a small line of text names the month of each shot ("a random day in january") and changes on the cut. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as one text layer per shot (`picsart_media_segment_shots` finds the cuts), white with a thin black stroke, about 7% of the frame's width in size, on two lines in clear space, never over the face, in the same place throughout; the months and any other wording the user's, or the recordings' own dates, never invented. Several clips to join first are a cut.

## /effects-photo-in-photo

Zoom through your photos, each one inside the last. The user gives: [your video, the photos and when]

Start from this preset: the picture zooms into a photo inside it, then into the next photo inside that one, and lands back on the video. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built full frame over the video, its sound playing on, about 1.25 s a photo: a still of the video (`speed: 0`), the user's 2 to 4 photos, or stills of the video when none are given, and last a still of the video at the time the effect ends, so it cuts back unseen. Each picture sits in the one before at scale `r` (about 0.26) as a white-bordered print centred at `h` in clear space, never over the face. For each zoom, with `c` the frame's centre and one easing on every layer, the outer picture's `scale` goes 1 to 1/r and its `position` c to c+(c-h)/r, while the inner's go r to 1 and h to c, and the picture after it, already showing, r² to r and h+r(h-c) to h; key times count from the scene's start, not the layer's.

## /effects-lights-up

The shot opens dark, then the light comes up on you. The user gives: [your video, and the cue if not the start]

Start from this preset: the shot starts dark and faded and the light comes up on the person over 3 to 4 s, from the start or on the user's cue. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from an `adjust` effect on the video keyed from exposure -2, brightness -0.2 and saturation -0.6 to 0, never darker, so the person stays visible, eased, the end on a beat when there is music; on a cue later in the video, down to dark in two frames first.

## /effects-slow-motion

One moment drops into slow motion, then catches up. The user gives: [your video and the moment]

Start from this preset: one moment plays in slow motion, then speeds up to catch the video again, while the sound plays on. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as muted copies of the video over the moment: at `speed` 0.5 for 2 s, then at 2 for 1 s, each `trim` going on where the last ended, so the 3 s cover 3 s of the video and it rejoins in sync; when the shot ends sooner, both parts shorten, the slow one always twice as long as the fast; never slower than 0.5 unless the video is 50 fps or more, since the motion turns choppy. On an action, a turn or a look with no speech under it, since lips would leave the voice, and never across a shot change.

## /effects-then-and-now

Your old photo with its year, then you today. The user gives: [your video, the old photo and both years]

Start from this preset: the user's old photo fills the frame with its year, then cuts to the video with this year's. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as the photo full frame over the video's first 2 s, at most half of a short video, a little faded (`adjust` saturation about -0.35, temperature 0.25) and pushing in from 1 to 1.06, then a hard cut, on a beat when there is music, to the video with its year for 2 s; both years big, white with a black stroke, in the same place, never over the face, while the sound plays on. The photo and its year are the user's, never invented.

## /effects-day-counter

Opens on a big DAY 24 card that ticks over. The user gives: [your video and the day number]

Start from this preset: the video opens on a plain full-frame card, DAY over a very big number that ticks from the day before to today's. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as a flat colour layer over the video's first 1.5 s, its sound playing on, with two text layers in one heavy condensed font (`anton`), the number about half the frame's width: the day before for 0.5 s, then today's popping from 1.15 to 1 in 0.25 s, only the number changing; key times count from the scene's start. The day number is the user's, never invented; day 1 shows alone.
