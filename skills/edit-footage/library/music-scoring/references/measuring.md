# Measuring a track

What `picsart_media_analyze_audio` returns, what scripts/music_fit.py makes of it, and what each
number can and cannot say. Marked **seen** (on real tracks), **listed** (the tool's description),
or **unverified**.

## Contents

- The call
- The energy curves
- What shows a drop
- Confidence and the tempo bins
- Without a shell
- With ffmpeg

## The call

`picsart_media_analyze_audio` with `url` (the track, or a video with sound), `async: false` (waits
about 20 s, then returns a receipt to poll with the status tool it names), and `include`
`["tempo", "beats", "onsets", "energy"]`. The event series (`beats`, `onsets`, `bpm_curve`) are
opt-in and capped by `max_events`, default 200, evenly subsampled beyond it (listed): for a track
over about a minute and a half at 128 BPM, raise `max_events` so the beats are not thinned.

The result (listed):

- `source`, with `durationSeconds`;
- `tempo`: `bpm` and `confidence`; `key`: `key` and `confidence`;
- `beats` and `onsets`: times in seconds;
- `energy`: `frameRateHz` and `curves`, a URL per curve: `rms`, `loudnessLufsShortTerm` and
  `spectralCentroid`;
- `notes`: what could not be measured, and why. A value that could not be measured is left out,
  never guessed.

## The energy curves

Each curve's URL holds a JSON array with one number per frame; frame `i` is at
`i / frameRateHz` seconds (listed; 50 frames a second seen). Save each as a file and name it in
the fit input's `curves`.

## What shows a drop

- On a mastered track the loudness (`rms`, `loudnessLufsShortTerm`) can stay flat from start to
  end: short-term LUFS sat at -13 and RMS near 0.27 through a track that clearly built (seen).
- The **spectral centroid** (brightness) showed the build: about 700 Hz in the filtered intro to
  about 2900 Hz at the peak (seen). So music_fit.py weighs brightness and onset density above
  loudness.
- A drop that opens over seconds is reported as `gradual`: there is no single frame to land the
  hit on, so accent it with a sound effect.
- No tool reports sections, a drop or an ending as such: they are read from the curves.

## Confidence and the tempo bins

- A key at confidence 0.10 was reported for a track asked in another key (seen). Below about 0.3,
  treat the key as unknown.
- Measured tempos fell in a few bins (117.45, 123.05, 129.20) across tracks asked at 118 to 128
  (seen), so the estimator is coarse: "asked 128, got 129.2" is not a miss (unverified). Fit the
  cuts to the measured beats, not to the BPM number.

## Without a shell

Read `beats` and `onsets` in the analysis itself: the beat grid is the beats; a drop shows as
onsets suddenly closer together; the ending is where the onsets stop. Place the drop and the end
by listening to the track, and say the fit was judged by ear.

## With ffmpeg

When the curves cannot be fetched but the track is on disk and ffmpeg runs there, decode it to raw
mono samples and give the file as `pcm`:

```
ffmpeg -i track.mp3 -ac 1 -ar 8000 -f s16le track.pcm
```

The script works out loudness, a brightness proxy and onsets from it. Beats still come from the
analysis; without them the cuts are not checked against the beat.
