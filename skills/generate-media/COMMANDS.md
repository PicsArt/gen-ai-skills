# Short commands for generate-media

A message whose first word is exactly one of these names (with the slash, or bare as a label: "repost this to TikTok" is no command) asks for that job. Match the whole name: `/clips` is not `/clipper`. Work as `generate-media` says, starting from the command's preset. Anything the user says wins over the preset; ask only for what is still missing.

## /product-background

Put your product photo on a clean studio background. The user gives: [your product photo]

Start from this preset: a background swap with picsart_image_change_bg: the user's product photo on a clean studio backdrop, a soft neutral colour with a soft shadow under the product, one call per photo. The product must come back as it was: check the result and say so if it changed. Quote it and get the go-ahead as the use case's SPEND says.

## /upscale-photo

Upscale a photo: bigger, sharper and cleaner. The user gives: [your photo]

Start from this preset: an upscale with picsart_image_enhance, one call per photo, nothing generated. Quote it, say the model sets the size and may not match one the user named, and get the go-ahead as the use case's SPEND says.

## /relight

Relight your video: a new light, time of day or weather. The user gives: [your video, and a look if you have one in mind]

Start from this preset: a relight of the user's own video: ask for the video first, then let the user pick the look themselves as the use case says: a ready-made light, time of day or weather, or their own custom lighting if you have picsart_media_choose_video_effect, which opens the looks board. Quote it and get the go-ahead as the use case's SPEND says, then give the relit video as a new copy, the original kept.

## /camera-move

Turn a photo or a prompt into a short shot with the camera move you pick. The user gives: [your photo or a prompt, and the camera move]

Start from this preset: one short video shot with the camera move the user picks, opening on their photo or made from their prompt. The moves are picsart_film_compile_prompt's move ids: locked off, handheld settle, slow push-in, slow pull-back, slow zoom in, slow zoom out, slow pan, slow tilt, pedestal, slider, tracking lateral, low tracking, follow behind, front tracking, handheld run, handheld shaky, chase, orbit, roll, dolly counter, crane up, crane down, push through, vehicle track, pass-by reveal, punch-in, whip pan, fast zoom in, fast zoom out, crash zoom, crash zoom out, snap tilt, drop reveal, through glass, POV walk, POV vehicle, mirror/insert POV, snorricam, drone establish, drone track, drone push-in, drone pull-back, helicopter pull, robot arm, rack focus, infinite zoom, earth zoom out, time-lapse, tilt-shift glide, pass through. When the user has not picked one, offer three that suit the picture; a move not on the list (a dolly zoom, say) goes in as their own words. Compile one run with picsart_film_compile_prompt as the film-shot-generation skill's Compile and verify says: kind run, the model, look with tone custom and a customTone that keeps the photo's own look, scene, space, the photo as image 1 with the job START FRAME, and one shot with sec, subject, the move id and the slots it names, where the camera ends written as an image (that skill's references/camera.md); on a close-up of a face keep to a simple move, or flag a kinetic one with its safer versions. The model is seedance-2.5 (the photo first in imageUrls, the compiled prompt verbatim, the first take at draft: true), or wan-2.7-i2v for a photo when that is missing (the photo as startFrame); with only a prompt and no photo, leave images out of the compile call and imageUrls and startFrame out of the generate call, a text-to-video shot; read picsart_model_params first. If the photo shows a real person, ask once before any paid call whether it is the user or someone who agreed to it, never assumed (in unattended pace written to openDecisions as blocking, stopping before the paid call), and on a no make nothing and say so briefly. Quote it with picsart_preflight and get the go-ahead as the use case's SPEND says, then picsart_generate and follow the job with picsart_job_status.

## /firegoat

Make a video with sound with Picsart Firegoat 1.0, up to 15 seconds. The user gives: [your video idea, and a frame or references if you have them]

Start from this preset: one new video with sound, made with Picsart Firegoat 1.0, Picsart's own video model: the model is picsart-video-firegoat, taken by its id, never the first row of a catalog search; picsart-video-firegoat-turbo only when the user asks for Turbo, or for a faster or cheaper take. Never switch to another model without asking. Ask only what they have not said of the idea, the length (5 to 15 seconds), the resolution (up to 1080p), the aspect ratio, and whether they have a first frame, a last frame, or reference images, clips or voices; get those as URLs as the use case's stage 2 says. Read picsart_model_params first and set only what it lists: a frame and references never go in as separate modes of one request: with no references, a first frame is startFrame and a last one endFrame; with any reference, leave both empty and put the first frame first in imageUrls, named in the prompt as IMAGE 1 - START FRAME, a last frame after it, named as the END FRAME (one picture used for both goes in once, named as both), and the other references in imageUrls, videoUrls and audioUrls. If a frame or reference shows a real person or carries their voice, ask once before any paid call whether it is the user or someone who agreed to it, never assumed (in unattended pace written to openDecisions as blocking, stopping before the paid call); on a no make nothing with it and say so briefly. Show the final prompt, quote it with picsart_preflight for the chosen settings, a zero estimate said as it is, and get the go-ahead as the use case's SPEND says, then picsart_generate and follow the job with picsart_job_status.

## /upscale-video

Upscale a video: sharper and up to 4K. The user gives: [your video, and how much bigger]

Start from this preset: an upscale of the user's own video, nothing generated in it: picsart_media_probe it, then the upscaler the use case's stage 1 names by its id (topaz-upscale-video, or flux-video-upscale for a clip of at most 20 s and 2K), never the first row of a catalog search; read picsart_model_params, quote it with picsart_preflight and get the go-ahead as the use case's SPEND says, then picsart_generate and follow the job with picsart_job_status. The result is a new copy, the original kept.

## /outpaint

Extend a picture or a video to a new aspect ratio. The user gives: [your picture or video, and the new aspect ratio]

Start from this preset: an outpaint of the user's own picture or video to the aspect ratio they name (ask for it when they have not): a video with the video outpaint model the use case's stage 1 names by its id, its length from picsart_media_probe; a picture with the image model, the picture first in imageUrls. The prompt says what fills the new edges and keeps the original as it is; check that it came back unchanged and say so if it did not. Quote it and get the go-ahead as the use case's SPEND says.

## /voice-change

Change the voice in your recording, the words and timing kept. The user gives: [your voice recording, and the voice you want]

Start from this preset: a voice change of the user's own voice recording, with the voice-changer model the use case's stage 1 names by its id (English or multilingual, by the language spoken): the recording as audioUrl and a voiceId picsart_model_params lists, in extra; offer a few of its voices when the user has not picked one. Before any paid call, ask once whether the voice in the recording is the user's own or belongs to someone who agreed to it; on a no, make nothing and say so briefly. Quote it and get the go-ahead as the use case's SPEND says, then give the new audio as returned.

## /song

Make a song with lyrics and vocals, or an instrumental, from your idea. The user gives: [your idea, a style or mood, your lyrics if you have them]

Start from this preset: one new song from the user's idea, sung unless they ask for an instrumental: ask only what they have not said of the style, the mood, the length, vocals or instrumental, and the language. Write the brief and pick the model as the music-scoring skill's references/prompt-grammar.md and its route (stage 3, the references it names) say, reading picsart_model_catalog with inputType music and then picsart_model_params, the model taken by its id, never the first row and never one marked preview. A song has no cut to fit, so take the length the user asked for as it is, with none of the route's padding for a video cut: set the duration to that length, or to the nearest step at or above it when the model has only steps, and when that step is longer than asked, say so in the quote; when the model takes no duration at all, say in the quote that its length can't be set. For a sung song write the lyrics (verse and chorus, in their language) and show them for the user's OK before any paid call, or take the user's own lyrics word for word; the words go only where the model's lyrics field takes them. Never imitate a named real artist's voice or reproduce existing lyrics: a request in the style of a named artist becomes genre, mood and instrument words. Quote it with picsart_preflight and get the go-ahead as the use case's SPEND says, then picsart_generate and follow the job with picsart_job_status, and give the downloadUrl. A song the user already has cannot be edited here: say so, and offer a new take.

## /motion-copy

Make your photo move like a reference video. The user gives: [your photo, and the video whose motion to copy]

Start from this preset: a motion copy: the person in the user's photo (upper body in frame) moving as the reference video moves, with the motion-control model the use case's stage 1 names by its id: the photo in imageUrls, the reference as videoUrl, its length from picsart_media_probe. Before any paid call, ask once whether the person in the photo is the user's own or belongs to someone who agreed to it; on a no, make nothing and say so briefly. Quote it and get the go-ahead as the use case's SPEND says. Putting someone into the user's own video, its place and camera kept, is /recast-video instead.
