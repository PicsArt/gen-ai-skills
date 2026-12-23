# Digicam roll

A compact camera fills the frame as its LCD blinks through snapshots and clips.

## Palette and colour roles

| Role | Colour | Where it belongs |
|---|---|---|
| Bezel | `#121313` | Inner screen edge |
| Glare | `#FFF5D6` | Reflection across the glass |
| Lamp | `#FF4939` | Recording indicator |

## The medium

Hold one camera body still over a soft background. The picture changes inside its display. The bezel, controls and faint diagonal glare make the screen feel recessed.

## Fit the inputs

Give a still about one second. Give moving shots about two seconds or enough to finish the action. Repeat for the supplied roll only. With one input use a shutter blink and let the camera drift closer.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Keep the camera, masks and changes of scale smooth. |
| Held | Give the subject a clear hold between changes. Keep video playing in the hold. |

**Boil.** Keep the photographed detail and graphic edges steady.

**Line width under a zoom.** Keep fine marks legible at the smallest crop. Scale the print and its border together.

## Motion habits and transitions

The example starts with two snapshots at 1.03 s each and a 1.97 s clip. Keep one continuous 10% push over the whole roll. Briefly darken the LCD at a change, clear the shutter within four frames at 30 fps and bring the tiny lamp back. Hold all the camera hardware in registration.

## Type

Tiny camera marks stay on the bezel. Put a requested date or label on the glass clear of the face. Check the reading time in [FRAME.md](FRAME.md).

## Scene features used

For `scene://digicam-roll`, give `media` one `{ assetId }` per photo or clip in order. Tune `push` to the crop and keep the camera and display moving together. Omit `fit` and `bounds` on the source to fill the LCD.

For a 1080 × 1920 canvas, the display is roughly 530 × 682 at centre (494, 807). Crop the media to that window. Parent the plate, display, focus marks and reflection to one transform. With unequal shot lengths, expand the layout and retime each picture and its blink together.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. No green backing or empty gap shows during the push.
2. The shot moves inside the camera. The blink stays inside the display.

## Do / don't

Keep the defining motion when changing the shot count. Avoid a second transition on top of it.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the design with the user's pictures, footage and approved copy. Leave the sample soundtrack and example subjects out.

## Proven on

Picsart Story Maker `DigicamAudio` uses 9 photos and 3 clips. The 15 s source has a seven-second excerpt. A six-shot roll with two clips was rendered at 1080 × 1920.
