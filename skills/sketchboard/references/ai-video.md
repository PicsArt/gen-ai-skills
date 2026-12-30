# An AI video, from the list to the clip

It is the user's money, and the board does all of it: the price, the run, the finished video. Nothing here is a job for you, except the
English sentences for `lines`. This page is for the user's questions.

## The 3D video or a picture

The list on the board chooses, says why, and shows the cheaper way with its price. **A story always goes with the 3D video.** In a film of the user's
own, the 3D video goes in when the camera moves, or a character or a thing goes more than 40 cm, up and down included. A picture or
words are enough only when everybody and the camera stay. You change nothing in it; asked why, answer with this.

## The price and the press

- The board gets the exact price by itself, when every entry in `lines` has its English sentence (SKILL.md, stage 3). A line changed
  after that needs its sentence anew, and then the price comes anew.
- **One press on the button with the price is one run.** Nothing of the user's leaves before it. There is no second question, not on the
  board and not in the chat. Only the user presses: a "yes, make it" in the chat gets the one line that says where the button is.
- "Is it ready?", "what went wrong?": the board shows it. Look with `picsart_sketchboard_read` and say it in one sentence: `state`, `note`
  and `paid` of that video are what is known. `"paid": "unknown"` is said as it is, never as "nothing was paid".
- **The row "Model"** has HappyWAN and Seedance 2.5, one for the whole film. HappyWAN is on by itself.
- **The row "Clips":** clips next to each other in the same place, with their 3D ready, can go into one AI video, up to 30 s: one price, one order, and a hard cut
  between two. The user taps them there. Each can still be made alone later, and then that newer one plays for its clip.
- **The first one is a draft in 480p.** "Finish it in Full HD" makes that same video sharp with Seedance; with HappyWAN it is made new and can look a
  little different. The button has the price.
- **"What have I spent?":** add up `paid` of everything in `films` and `stills`, nothing else: `credits` there is only an estimate. What is left: `picsart_balance`.
- **Something was changed since:** an AI video that is there stays as it was made, also a draft. Before the user finishes it in Full HD, say that it is from
  before the change: "Make again" makes it new, as a draft. The board says it there too.
- **It failed: never make it yourself**, and never set it back to be asked for again. Another try is another press, at its own price.

## Something in the AI text is wrong

The user quotes a sentence of "The text for the AI", or says that it doesn't fit. Read it with `want: "aiText"` and the clip as `id`, find
where the sentence comes from, and correct it there:

- **What a camera does:** a change of the clip with `{"camera": n, "told": "<the right sentence>"}` (camera.md; story.md says how it begins in
  the chat). What `told` says itself about the picture, how close it is or who stays in it, isn't said again as measured.
- **What somebody does:** their line under "What happens"; the user taps it, or says it and you change the 3D.
- **How somebody or a place looks, or the film:** the card, or `film/look` (story.md).
- Everything else the board writes from the 3D. When it is wrong there, say so in one sentence, and offer the camera's sentence or
  "Anything else?" for what the user wants instead.

## The pictures of characters and places

A clip's AI video needs a picture of everybody in it and of its place. The board makes them, never you, for one price on its button. It asks for
them as soon as the looks have their English sentences (`lines`).

- **A character is made once:** one picture that shows them from the front, the side and the back with a large face, made from the words on their card,
  5 credits. There is nothing to choose, it counts as soon as it is there. So what the card says is what they get: story.md, "The characters".
- "Another one" makes a new picture of that character at a new price, with a few words on what should be different if they like. The earlier ones
  stay, and a tap takes one of them back for free.
- **A place has four to choose from**, in one picture, 5 credits. The user taps the one they like on its page. Choosing is free, and they can choose
  another one at any time. "Four others" makes four new ones at a new price; the earlier ones stay.
- **Made from somebody else** (`from`): Little Ada's picture is made from the one of Ada, so Ada comes first; the evening
  kitchen comes after the morning one. Without that picture works too, it is a button on her page. Another Ada later: Little Ada's picture has to be confirmed or made again.
- **Other words on the card later:** the picture there no longer counts by itself. A tap says that it still fits, or the user gets another one.
- **A film from before**, where a character was chosen from four: that choice stays. "From all sides" is then offered for it, never needed.
- **"From your images and characters"**, for a place "Add a picture of the place": on the page of a character or a place the user takes a picture or a saved character of their own instead. That
  happens only there: in the chat say where to tap, and never open `picsart_asset_choose_characters` for it.
- **The AI video's button is off:** the board names who has no picture. Asked why, say it in one line: "Ada needs her picture first,
  and the kitchen has to be chosen." Never choose for them, and make no pictures of your own for it, not in another tool either.
- **The board says that it is a try-out:** then the pictures are only drawn and the video is one made before, nothing is sent and nothing
  is paid. Say it like that. The real ones can't be made here yet.
