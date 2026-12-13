# Contact sheets and working plots

[Back to the report](../report.md) · [Interactive edition](../report.html#replay) · [Full-size photograph](notebook.jpg)

Select any picture to see the original file. Frames count from zero in the video.

## The edge of the notebook

The last four samples are consecutive frames. I checked them for a glimpse of the writing as the phone moved.

| Frame 0 · 0.00 s | Frame 96 · 3.20 s |
| --- | --- |
| [![Frame 0 · 0.00 s](frames/f01.png)](frames/f01.png) | [![Frame 96 · 3.20 s](frames/f02.png)](frames/f02.png) |

| Frame 148 · 4.93 s | Frame 285 · 9.50 s |
| --- | --- |
| [![Frame 148 · 4.93 s](frames/f03.png)](frames/f03.png) | [![Frame 285 · 9.50 s](frames/f04.png)](frames/f04.png) |

| Frame 359 · 11.97 s | Frame 549 · 18.30 s |
| --- | --- |
| [![Frame 359 · 11.97 s](frames/f05.png)](frames/f05.png) | [![Frame 549 · 18.30 s](frames/f06.png)](frames/f06.png) |

| Frame 625 · 20.83 s | Frame 670 · 22.33 s |
| --- | --- |
| [![Frame 625 · 20.83 s](frames/f07.png)](frames/f07.png) | [![Frame 670 · 22.33 s](frames/f08.png)](frames/f08.png) |

| Frame 671 · 22.37 s | Frame 672 · 22.40 s |
| --- | --- |
| [![Frame 671 · 22.37 s](frames/f09.png)](frames/f09.png) | [![Frame 672 · 22.40 s](frames/f10.png)](frames/f10.png) |

| Frame 673 · 22.43 s | Ruling at frame 625 |
| --- | --- |
| [![Frame 673 · 22.43 s](frames/f11.png)](frames/f11.png) | [![Ruling at frame 625](page.png)](page.png) |

## Purple pixel tests

Bright patches are candidates for the barrel. The hand moves across the page twice.

| Frame 98 · 3.27 s | Frame 130 · 4.33 s | Frame 210 · 7.00 s |
| --- | --- | --- |
| [![Frame 98 · 3.27 s](frames/m98.jpg)](frames/m98.jpg) | [![Frame 130 · 4.33 s](m130.jpg)](m130.jpg) | [![Frame 210 · 7.00 s](frames/m210.jpg)](frames/m210.jpg) |

| Frame 275 · 9.17 s | Frame 363 · 12.10 s | Frame 470 · 15.67 s |
| --- | --- | --- |
| [![Frame 275 · 9.17 s](frames/m275.jpg)](frames/m275.jpg) | [![Frame 363 · 12.10 s](frames/m363.jpg)](frames/m363.jpg) | [![Frame 470 · 15.67 s](frames/m470.jpg)](frames/m470.jpg) |

| Frame 500 · 16.67 s | Frame 526 · 17.53 s | Frame 560 · 18.67 s |
| --- | --- | --- |
| [![Frame 500 · 16.67 s](frames/m500.jpg)](frames/m500.jpg) | [![Frame 526 · 17.53 s](frames/m526.jpg)](frames/m526.jpg) | [![Frame 560 · 18.67 s](frames/m560.jpg)](frames/m560.jpg) |

## The thumb, shadow and grip

I inspected these for other landmarks as the black end slipped out of view. The frames came from [opt.py](experiments/opt.py).

| Frame 130 · 4.33 s | Frame 135 · 4.50 s |
| --- | --- |
| [![Frame 130 · 4.33 s](frames/hand130.jpg)](frames/hand130.jpg) | [![Frame 135 · 4.50 s](frames/hand135.jpg)](frames/hand135.jpg) |

| Frame 148 · 4.93 s | Frame 171 · 5.70 s |
| --- | --- |
| [![Frame 148 · 4.93 s](frames/hand148.jpg)](frames/hand148.jpg) | [![Frame 171 · 5.70 s](frames/hand171.jpg)](frames/hand171.jpg) |

| Frame 193 · 6.43 s | Frame 217 · 7.23 s |
| --- | --- |
| [![Frame 193 · 6.43 s](frames/hand193.jpg)](frames/hand193.jpg) | [![Frame 217 · 7.23 s](frames/hand217.jpg)](frames/hand217.jpg) |

| Frame 236 · 7.87 s | Frame 263 · 8.77 s |
| --- | --- |
| [![Frame 236 · 7.87 s](frames/hand236.jpg)](frames/hand236.jpg) | [![Frame 263 · 8.77 s](frames/hand263.jpg)](frames/hand263.jpg) |

| Frame 286 · 9.53 s | Frame 339 · 11.30 s |
| --- | --- |
| [![Frame 286 · 9.53 s](frames/hand286.jpg)](frames/hand286.jpg) | [![Frame 339 · 11.30 s](frames/hand339.jpg)](frames/hand339.jpg) |

| Frame 356 · 11.87 s | Frame 450 · 15.00 s |
| --- | --- |
| [![Frame 356 · 11.87 s](frames/hand356.jpg)](frames/hand356.jpg) | [![Frame 450 · 15.00 s](frames/hand450.jpg)](frames/hand450.jpg) |

| Frame 519 · 17.30 s | Frame 561 · 18.70 s |
| --- | --- |
| [![Frame 519 · 17.30 s](frames/hand519.jpg)](frames/hand519.jpg) | [![Frame 561 · 18.70 s](frames/hand561.jpg)](frames/hand561.jpg) |

## Along the pen

The 30 narrow strips are in time order. The three stacked brightness profiles in the right column sample different parts of the barrel.

| Rotated strips | Raw profiles |
| --- | --- |
| [![Rotated strips](stripes.png)](stripes.png) | [![Raw profiles](strprof.png)](strprof.png) |

| Frame 130 | Eleven samples |
| --- | --- |
| [![Frame 130](orig.png)](orig.png) | [![Eleven samples](strip.png)](strip.png) |

| Cap over time | Detection traces |
| --- | --- |
| [![Cap over time](time.png)](time.png) | [![Detection traces](plot.png)](plot.png) |

## The stripe correction

Each pair compares the original strip offset on the left with the corrected version on the right. Look especially at the far right of each time plot.

| Unaligned profiles · early | Unaligned profiles · corrected |
| --- | --- |
| [![Unaligned profiles · early](pr2.png)](pr2.png) | [![Unaligned profiles · corrected](replay/pr2.png)](replay/pr2.png) |

| Cap-aligned profiles · early | Cap-aligned profiles · corrected |
| --- | --- |
| [![Cap-aligned profiles · early](pr.png)](pr.png) | [![Cap-aligned profiles · corrected](replay/pr.png)](replay/pr.png) |

| Enhanced samples · early | Enhanced samples · corrected |
| --- | --- |
| [![Enhanced samples · early](en.png)](en.png) | [![Enhanced samples · corrected](replay/en.png)](replay/en.png) |

## Reconstructing strokes

| Stripe taper | Frequency bands |
| --- | --- |
| [![Stripe taper](widths.png)](widths.png) | [![Frequency bands](bands.png)](bands.png) |

| Projected length | Changes in angle |
| --- | --- |
| [![Projected length](rough.png)](rough.png) | [![Changes in angle](sim.png)](sim.png) |

| Separating gestures | Cap height |
| --- | --- |
| [![Separating gestures](strokes.png)](strokes.png) | [![Cap height](st2.png)](st2.png) |

| Varying the weights | The last 30 samples |
| --- | --- |
| [![Varying the weights](tune.png)](tune.png) | [![The last 30 samples](last.jpg)](last.jpg) |

| First timeline | Two o gestures |
| --- | --- |
| [![First timeline](../pen-motion.png)](../pen-motion.png) | [![Two o gestures](two-loops.png)](two-loops.png) |

| Timeline preview | Final preview |
| --- | --- |
| [![Timeline preview](frames/sample.png)](frames/sample.png) | [![Final preview](frames/confirm.png)](frames/confirm.png) |

## After the photograph

![The original motion estimates alongside the ink in the photograph](motion-and-ink.png)

[See the notebook](notebook.jpg) · [Return to the report](../report.md)
