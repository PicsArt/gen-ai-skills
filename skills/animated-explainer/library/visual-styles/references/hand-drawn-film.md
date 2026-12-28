# Hand-drawn film

A hand-drawn 2D feature film: tall, elegant figures with a thin dark line and flat muted colour, in painted sets under
light film grain. Quick comic timing, then quiet close shots. Western, not anime. It fits any story: the script picks
the genre, place, season, light and weather.

## Finish

- **Characters in a dusk set:** `adjust` brightness -0.05, saturation -0.12, temperature 0.08. Match them to the set
  in any other light.
- **Print:** one adjustment layer above every shot, inside the stage scene: `gaussian_blur` 0.6; `glow` threshold 76,
  radius 24, intensity 0.35, knee 25; `adjust` saturation -0.08, temperature 0.06.
- **Film:** `analog_film_finish` on the root `scene_ref` only: grain 0.22, grainSize 1.6, dust 0.04, vignette 0.22,
  tint `#e8a86a`, tintAmount 0.08.

## Palette

Muted, a little dusty, from one family per film: quieter colours in the sets, the stronger ones in the outfits. Ink is
a warm dark brown, never black. For a rainy autumn dusk: dusty pink, mauve and warm grey sets; ochre, bottle green and
burgundy outfits; lamps `#ffcf87`.

## Pictures

The cast is `poses`: one drawn picture per pose, swapped on a hard cut. The very first base passes
[the style picture](animated-story-flow.md#the-style-picture) as its reference, and every new picture passes it last.
A pose edit passes only the picture it changes. Characters come on pure white and are cut out. Fill in the brackets:

- **Character:** "Full-body character drawing for a hand-drawn two-dimensional animated feature film, Western
  feature animation style, not anime. [Age, build, face, hair, outfit and colours], tall and elegant with stylised
  angular proportions, long neck, strong nose. Stands relaxed in three-quarter view facing right, arms loose, hands
  empty, [expression]. Thin dark brown ink line of uneven weight, flat cel colour with one soft shade tone, muted
  colours. Whole figure visible with space around it, plain pure white background, no ground shadow, no text."
- **Next character:** "A different character from the same animated film as the reference picture, drawn in exactly the
  same style, line and shading. [Who.]" End it like the first.
- **Pose:** "The same person in the same clothes, drawn in exactly the same style, line and colours as the reference
  picture. New pose: [pose]." End it like the first.
- **Second stride of a run:** "The next drawing of the same run, at the same size: the legs pass under the body, one
  foot flat with the knee bent, the other knee forward with its lower leg folded back." Count the legs before using it.
- **Close shot:** "A close shot from the waist up, side three-quarter view facing [left], forearms resting in front at
  waist height. The body runs off the bottom edge; clear white space above and on both sides." Edit it once for closed
  eyes.
- **Set:** "A painted background for the same animated film the reference picture comes from: only its painting manner
  and muted colours, no people. [Place, time of day and weather], a wide side view at eye level, open ground across the
  whole lower third."

## Motion habits

- **Run:** two stride drawings swapped 8 times a second, a 20 px bob, a 3 degree lean. Two blurred copies (blur 6)
  trail 110 px behind at 0.3 opacity and 210 px at 0.16. Drawn dust or splash strokes at each footfall for 0.17 s.
- **Stop:** skid leaning back 15 degrees, then 9. The next pose lands squashed, stretches, and rests within 0.35 s.
- **Turn:** squash to 0.82 wide in 0.06 s, cut to the next pose at 1.16 wide, settle in 0.33 s. The camera pushes in
  with it. Never squeeze a pose thin like paper.
- **Drawn wipe,** when the story has something to wipe with (water, smoke, leaves, dust): 0.75 s, centred on the cut.
  For water, a scalloped wave (`#a98c92`, outline `#54474f` 5 px, a paler `#e6d2c3`
  edge) with inner tone bands, foam lines, streaks, flecks and drops flying ahead. A flat shape alone looks unfinished.
- **Quiet close:** breathing 2.5 px, blinks of 0.13 s by swapping to the closed-eyes picture, a slow lean of 38 px,
  a push from 1.03 to 1.12.
- **Ground:** a soft contact shadow under every figure, `#241a22` at 0.42, blur 7. On wet ground add a mirrored copy
  of the figure at opacity 0.16 to 0.2, blur 10.

## Shots

4:3 at 24 fps by default. Open wide, play the comic action, then come in close. Hold the last shot longest.
Match where people look across each cut; mirror a pose when needed.

## Sound

Footsteps and the sounds of the place, then acoustic music that suits the story, quieter under the close.

## Type

None in the picture. A title, when asked for, is a slim cream serif on the last fade.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Every figure has a contact shadow, and a reflection when the ground is wet.
2. Line weight and size match between the two poses at each cut.
3. The faces are the clearest thing in a close shot.
4. No white fringe around a cut-out figure.

## Do / don't

- **Do** build it as an editable scene from pictures and drawn shapes; check a contact sheet at 2 fps.
- **Don't** use anime eyes, thick outlines, saturated colour or constant camera moves.
- Fluid full acting is out of reach: tell it through strong poses.

## Originality guard

Invent the people, the clothes and the places. Never copy a known film's characters, shots or story.

## Proven on

A violin maker runs along a wet quay, misses the last ferry, and the captain turns back for them (15 s, 1440×1080).
