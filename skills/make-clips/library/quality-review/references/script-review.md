# The script review

A short can be built right and still mean nothing: every line says what to click, none says why
the viewer should care, and the recording never shows the result. Review the script once it is
written and before anything is built, voiced or generated, so a video that should not be made
costs nothing.

It answers three things, each with quotes from the script:

1. **Worth making?** A viewer problem, a result the footage shows, and something the viewer can do
   after watching. Without a result on screen, the verdict is **drop**.
2. **The why**, in one sentence: the viewer's problem → what they will be able to do → the proof on
   screen. A script with no why fails.
3. **Room to improve**: the lesson's insight, a reason in every step, a length that fits the
   lesson, an ending a viewer would save, and no promise the footage does not keep.

## Run it

1. Write the plan: the kind, the why, the takeaway, and each beat with its words, its time, and
   what the still at that moment shows. A beat shows its result only where the still shows the
   change itself: the new picture, the value on the card, the before beside the after. A change
   that is only words in a chat reply ("brown trousers and suspenders now") is a promise, not a
   result. A recording that ends on the request sent ends before its result.
   Write it as `scripts/script_review.py` reads it (its header lists the fields), with what each
   still shows as `shows`, and `result: true` only on a beat whose still shows the change itself.
   From this skill's folder, run `python3 scripts/script_review.py <file>`.
2. Answer these, quoting the line and the still:
   - **Insight**: does it teach the one thing a viewer would not guess? The clicks are not the
     lesson; what the tool kept or decided is. "The coffee shot is now a close-up" shows a click;
     "Faces go close. The jumps stay wide." teaches what the assistant chose.
   - **Promise**: is everything the hook and the lines claim on a still? "New outfit, done" over an
     outfit that changed only in text is a no.
   They are the script's two `look` items, `insight` and `promise`: answer them in `answers`.
3. Every no gets its fix as rewritten lines, never as advice: `beat: "old" → "new"`. Write them
   into the plan.
   Run the script again.
   The rounds are picsart-video-rules's (Evaluation).

Check the rest as well: a step that states only the click, a beat too short for its words, a
lesson squeezed by its hook and ending, and a takeaway that never reaches the screen.
Where you run commands, the script decides these; it names a step with no reason `step_reasons`
and a squeezed lesson `lesson_time`.
"Follow for more" is a call to action, not a takeaway: the payoff or the ending carries a rule or
a tip first ("Ask in chat for the whole list; use the card for one shot"). Words inside a control
label (such as "Paste without formatting option" or "Open or Create menu") do not count as a
step's reason; purpose clauses such as "to preserve edits" or "to keep editing in the same tab"
remain outside the label.

## The verdict

Report it in this form:

```
Verdict: make | make with changes | drop
Why: <problem> → <what the viewer can do> → <the proof on screen>
Changes:
- <beat>: "<old line>" → "<new line>"  (<item>)
Rescue: <the footage that would save it>      (drop only)
```

Where you run commands, take the `Why` and `Changes` lines from the script's `why` and `fix` lines.

- **make**: every item says yes. Build it.
- **make with changes**: build only once the rewrites are in and every item says yes.
- **drop**: nothing is built or charged for it. Give the reason with the quote that shows it, and
  the rescue: the footage that would save it, or the smaller lesson the footage does hold
  ("send one image back to fix, not the fixed image").

The script marks these `change` and `drop`, with `rescue` for a drop, and a change is built only
once the script says yes. `open` means an item is unanswered.
Answer every item before you report.
