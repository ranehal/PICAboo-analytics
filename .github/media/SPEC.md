# Pickaboo Analytics: launch film spec

**Goal.** Show the exact distance between a gadget's high and today's price.

**Idea.** One technical drawing sheet, 5900 × 3300 px. Dimension lines measure taka instead of millimetres.

## Output

1920 × 1080, 30 fps, 20.3 s (609 frames), H.264 with AAC sound, no voiceover. Built as HTML with a paused GSAP timeline and rendered frame by frame with HyperFrames.

## Time

Music at 129.9 BPM: one beat is 0.462 s, or 13.9 frames. Cuts and landings are placed against that beat.

## Look

- Paper `#e6e7eb` with a 60 px grid, ink `#16161c`, violet `#5326d6` only for today's price
- Instrument Sans 700, DM Mono for measures
- Lines 4 px, price line 9 px

## Motion

- One continuous camera, 5 moves of 0.7 to 1.1 s, `power3.inOut`; it ends by showing the whole sheet
- Lines are drawn, never faded in
- Letters rise 60% of their height, 0.016 s apart
- Titles stand still once they have landed; the end card holds

## Shots

| Time | Frames | What happens |
|---|---|---|
| 0 to 3.6 s | 0 to 107 | JBL Go 5: ৳9,720 on 7 October, ৳5,779 on 24 December. "৳3,941 apart." |
| 3.6 to 8.2 s | 108 to 245 | Its price line, drawn to scale |
| 8.2 to 10.5 s | 246 to 314 | Tapo C212: ৳3,090 to ৳2,280 |
| 10.5 to 12.2 s | 315 to 365 | Anker Nano 45W: ৳3,999 to ৳2,970 |
| 12.2 to 13.7 s | 366 to 410 | Galaxy S26 Plus: ৳174,999 to ৳139,999 |
| 13.7 to 15.7 s | 411 to 470 | Pull back: 14,514 gadgets on one sheet |
| 15.7 to 20.3 s | 471 to 608 | End card: "Measure twice, buy once." |

## Not allowed

No floating phones, no reflections, no centred layouts. No dark void with a glow, no purple gradient, no invented numbers or reviews.

## Facts

- Every price, date and total comes from this repo's own recorded data. The dashboard on screen is the live page.
- A price counts as a low only if it has been at least 3% and ৳1 higher before.

## Sound

Music: Mixkit, free licence. Effects: Pixabay licence. The sounds sit on visible actions.
