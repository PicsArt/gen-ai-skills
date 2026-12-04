# Music under speech

Use the spoken lines' timings to set the music layer's `animations.volume` keys.
Treat lines separated by less than 0.8 s as one stretch. For each stretch, start at volume 30 at 0.15 s
before speech and reach 15 when speech starts. Hold 15 through the end of speech, then return to 30
over 0.6 s. At each music-layer boundary, keep any key already at that timestamp. If the boundary cuts
through a dip and has no key, add one using the curve's volume there. Drop keys outside the layer.
For example, when music and speech both start at 2 s, keep the single volume-15 key at 2 s.
