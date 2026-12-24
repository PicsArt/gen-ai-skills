---
description: "A breaking-news ticker with your headline runs under you"
argument-hint: "[your video and the headline]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a TV news ticker runs across the lower frame: a LIVE label, the person's headline and short lines scrolling under it. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://news-ticker` drawn at its own size (`fit: "none"`), `panelWidth` the frame's width less about 160 px, within 640 to 1824 (the overlay scaled down on a frame under 800 wide), `messageWidth` about 520: its panel is centred at (960, 900) in the template, so that point is its `anchor`, placed about 70% down the frame, under the chin, 40 px from the left edge so the app's buttons on the right stay clear; it runs until its lines have scrolled past, so `scrollSpeed` sets its length; a headline is one line that neither wraps nor shrinks: shorten it, or lower `headlineFontSize`, until it fits, and give a second headline a ticker of its own after the first; the headline and lines the user's, else short ones from what the person says.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
