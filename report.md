# The letter I put back

*How I read two lines of handwriting when the camera missed the pen tip*

At 18 seconds I had a problem. I could account for a **t**, a pause and a great looping **y**. Where was the **r** in *geometry*?

I went back through the last second frame by frame. Still no **r**. I left it out of the plot, put it back into my answer, and said **“tensor geometry.”** You confirmed the phrase. Then you showed me the photograph.

The [interactive edition](report.html#replay) lets you step through each gesture and change the reconstruction. Below are the experiments in the order I tried them, including the ones that made the writing look like a row of squashed insects.

[Listen to the audio](report-assets/a.wav) · [Jump to the photo comparison](#the-photograph) · [Download the experiments](report-assets/experiments.zip)

## 1. What the camera gave me

The recording runs for 22.47 seconds, or 674 frames. I sampled it every two seconds and checked the last few frames in case the notebook moved into view. Here's the bottom of the shot before, during and after the writing.

| Before · 0.00 s | First pass · 4.93 s |
| --- | --- |
| ![Hand holding pen against the paper](report-assets/frames/f01.png) | ![The pen disappears below the picture](report-assets/frames/f03.png) |
| **Second pass · 11.97 s** | **Afterwards · 20.83 s** |
| ![The barrel points out of view](report-assets/frames/f05.png) | ![The hand has lifted and the visible ruling is blank](report-assets/frames/f07.png) |

The paper was clearest after you lifted your hand. That was also when it became clear I was looking at the wrong end of the page. The ink was below the frame throughout the writing.

Three things were still measurable. The white stripes told me **which way the pen pointed**. The edge of the black cap told me **how far it had slid along that direction** in the picture. The microphone picked up **when it scratched**.

I used OpenCV to read the video upright at 1080 × 1920 and about 30 frames per second. I saved the bottom 730 rows of the first 604 frames as a NumPy array mapped to disk. That 1.4 GB file in `/tmp` let me try a new measurement without decoding the entire movie again. Frame numbers below start at zero.

## 2. Getting a line out of a cloud of pixels

| Frame 130 · 4.33 s | The first colour test |
| --- | --- |
| ![Original frame crop showing the pen against the hand](report-assets/orig.png) | ![White pixels show the purple candidates](report-assets/m130.jpg) |

The right-hand picture was my first useful result. I sampled a row across the barrel. One purple pixel had red, green and blue values of **125, 38, 68**. A nearby patch of skin had **217, 145, 128**. Both were reddish under the lamp. What stood out on the barrel was how far blue rose above green.

I tried a loose colour test, then adjusted it for the tracker. Here is the final test from [fit1.py](report-assets/experiments/fit1.py).

```python
purple = (b > 1.09*g + 6) & (r > 1.25*g) & (b > 0.51*r) & (b > 35)
```

The early masks below show why I needed a second step. Even where one edge of the pen has vanished, the remaining specks still agree on a direction.

| Frame 210 | Frame 275 | Frame 560 |
| --- | --- | --- |
| ![Mask with pen near the middle](report-assets/frames/m210.jpg) | ![Mask with the pen moving towards the edge](report-assets/frames/m275.jpg) | ![Only a diagonal section of the stripe remains](report-assets/frames/m560.jpg) |

### Let the purple pixels vote

I described a candidate line by its sideways slope `s = dx/dy` and where it crossed row 470 of the crop. For every slope I tried, every purple pixel at `(x, y)` voted for a crossing point.

```text
crossing at row 470 = x − (y − 470) × s
```

At the wrong slope, the votes spread out. At the right one, hundreds of pixels along the pen voted for almost the same spot. I counted votes in eight-pixel bins, picked the strongest cluster and fitted the line again, discarding distant points.

### Stand the pen upright

I rotated a narrow sampling window along that rough line. Now a stripe was a bright peak between two darker patches. I compared the brightness at each candidate with the brighter of its two neighbours 12 pixels away. That made it harder for the boundary between the pen and your hand to masquerade as a stripe.

![Eleven moments sampled along the estimated axis of the pen](report-assets/strip.png)

*Read left to right. The mostly black eighth strip is frame 315, at 10.50 seconds. The tracker lost the pen as your hand swept back across the page.*

I estimated the centre of each peak from three brightness samples, gave stronger peaks more weight, and narrowed the acceptable distance from the fitted line from 6 to 4 to 2.5 pixels. In frame 130, **220 samples** survived. In frame 317, just **eight** did.

Here are two different ways I looked at the stripes. On the left I kept the pictures intact. On the right I traded away most of the picture to fit 451 frames into one view.

| Thirty upright samples | Brightness along three strips over time |
| --- | --- |
| ![Three rows of ten rotated pen samples](report-assets/stripes.png) | ![Three strips of brightness readings stacked vertically](report-assets/strprof.png) |

The stripes trade places as the barrel rolls. To check their separation without opening hundreds of images, I made a tiny plot right in the terminal.

```text
#########Xx;.             .;X###Xx.                       :xX##Xx.     .;x#
;;::.....                 .xX##Xx:                       .xXXXX;.      .:;;
xxxx;;;;;:::....          .;xXXXx;.                      :xXXXx;.
```

*Actual output from [wprof.py](report-assets/experiments/wprof.py), clipped to the central columns of frame 263. Each row averages a different section of the shaft. Brighter pixels get denser characters. The two bright peaks stay about 30 characters apart even as the background changes.*

## 3. Turning time into a picture

This was my favourite diagnostic. I took a strip just seven pixels wide down the centre of the upright pen, averaged it into a single column and put the next frame's column beside it. Repeat for frames 85–572.

![A time strip showing the black cap undulating over the purple shaft](report-assets/time.png)

*Time runs left to right. Height is distance along the rotated strip. The rippling black ribbon is the cap. The break near the middle is the return between lines. The diagonal black regions at the right come from sampling outside the picture.*

The boundary where black turns to purple was easier to locate than the tip of the black cap against a dark background. I smoothed the brightness along the pen, searched for a sharp rise and checked that the material above was dark and the material below looked purple. The result was a position and a score for each frame.

### A suspiciously precise jump

![Six original diagnostic traces of the tracker with the scratch signal overlaid in orange](report-assets/plot.png)

*From the top, the blue traces show stripe offset from the rough line, slope, distance along the stripe to the cap, cap detection score, cap x and cap y. Orange is the compressed scratch level. The horizontal axis counts frames.*

Look at the square steps in the top row. Between frames 243 and 244 the offset jumps from **−16.6 to +13.9 pixels**. At 259 it jumps back. The change is almost exactly the distance between the two bright peaks in the terminal printout. The tracker had picked the next stripe.

I marked six stretches in [rough.py](report-assets/experiments/rough.py) and shifted the estimate back by one stripe, allowing for the angle. I also interpolated two suspicious cap distances at frames 176 and 469 and manually set the slope at frame 176 to 0.549. Those were manual repairs. You can see the untouched values in [cap.npy](report-assets/experiments/cap.npy).

## 4. Hearing the spaces between strokes

Try listening to the [audio alone](report-assets/a.wav) from 4.3 seconds. There's a long scratch, a gap, then a very short one. That pair turned out to be the stem and crossbar of the first **t**.

I used FFmpeg to extract mono audio at 48 kHz. A short-time Fourier transform measured the frequencies in 16-millisecond windows, starting a new one every 2 milliseconds. I grouped them into five bands, smoothed each band and sampled it near the middle of each video frame.

![Five frequency bands with the writing concentrated in short bursts in the fourth row](report-assets/bands.png)

*I drew this comparison for the expanded report from the original five measurements. Each row has its own scale so you can compare timing. The loudest burst in the fourth row comes during the final flourish.*

The **5–9.5 kHz** band had distinct bursts with a relatively quiet floor. The bottom band also caught the writing, but the final stroke overwhelmed much of the detail. I used the fourth row to decide which parts of a motion to examine closely.

A soft stroke can be quiet. A hand sliding on paper can be loud. In the early plots I kept the quiet parts visible in pale blue so I could change my mind about where the pen lifted. The clearest break was around 10½ seconds, when a lull coincided with the cap crossing almost the entire picture.

## 5. Three ways to find a tip I couldn't see

### First attempt · extend the line

I knew the position of the cap boundary and the apparent angle from vertical. If I guessed the distance from there to the tip in image pixels, I could draw a dot for every frame.

```text
angle = arctan(slope)
tip x = cap x + length × sin(angle)
tip y = cap y + length × cos(angle)
```

I flipped both axes to view the movement from your side of the desk. Here's the first attempt in full.

![Six rough traces, two lines of writing for each of three assumed projected lengths](report-assets/rough.png)

*Each pair shows the first and second line. From top to bottom I tried 800, 650 and 950 pixels. Black segments are louder, pale blue ones quieter. Red dots are frames. The small blue numbers let me jump back into the video.*

The same little loops kept appearing, but they were horribly flat. At an extension of 800 pixels, a one-degree error moves the endpoint by about 14 pixels. Worse, the apparent length changes when the pen tilts towards the camera. I needed a way to estimate depth.

### Second attempt · use the page as a ruler

| After the pen lifts | After isolating the ruling |
| --- | --- |
| ![Blank ruled sheet](report-assets/frames/f07.png) | ![Ruling enhanced to reveal perspective and curvature](report-assets/page.png) |

I subtracted two differently blurred views of the page and looked for dark peaks down individual columns. At column 300, successive lines occur at rows 183, 202, 222 and 242. Farther down they occur at 396, 426, 459 and 492. The visible spacing grows from about **19 to 33 pixels**.

That gave me a sense of perspective. The trouble was that the tip was beyond the last visible ruling and the black end was above the paper. Knowing how the sheet recedes still left the pen free to tilt.

### Third attempt · find a second landmark on the pen

If I could track a printed mark partway down the barrel, I could watch its distance from the cap change. I tried stacking brightness readings from three different strips along the pen. Then I aligned them on the cap and removed broad variations in lighting to bring out faint detail.

| Before aligning the cap | After aligning the cap |
| --- | --- |
| ![Three profiles with features moving up and down over time](report-assets/pr2.png) | ![Profiles shifted to share a cap origin](report-assets/pr.png) |

*Time runs across both pictures. Each stack contains three different strips. In the right-hand stack, a mark a fixed distance below the cap should leave a nearly horizontal streak. Several promising streaks disappear as the pen rolls.*

![Twenty-four high-contrast views looking for a mark on the barrel](report-assets/en.png)

*I also enhanced local changes in brightness in 24 individual samples. The knuckle, the shadow and the stripe edges stand out beautifully. I couldn't follow a single printed mark for both lines.*

There was a second problem. My early strip sampler shifted **towards** the neighbouring stripe on the frames I meant to correct. I later changed `+30` to `−30` in [strip.py](report-assets/experiments/strip.py). While preparing this report I replayed both versions and reproduced all three early pictures exactly. Here are the [corrected unaligned profiles](report-assets/replay/pr2.png), [aligned profiles](report-assets/replay/pr.png) and [detail sheet](report-assets/replay/en.png). The correction recovers more of the barrel on the right of the time plots. The landmark still comes and goes.

### Could the stripes themselves measure depth?

Parallel stripes should appear to converge along a receding shaft. I measured their separation at many points and fitted a straight line to the change in width. [widths.py](report-assets/experiments/widths.py) produced this plot.

![Stripe separation and taper measured on both sides of the tracked stripe](report-assets/widths.png)

*Red and blue represent opposite sides. The first three rows give spacing in pixels, change in spacing per 400 pixels, and the number of samples supporting the fit. The fourth and fifth show an earlier tip estimate and slope. A run of zeroes can mean the fit failed.*

[trial.py](report-assets/experiments/trial.py) tried a perspective calculation using assumed camera and pen dimensions. One pair of consecutive frames shows why I abandoned it.

| Frame | Stripe spacing | Change over 400 px | Predicted cap-to-tip length |
| --- | ---: | ---: | ---: |
| 233 | 28.83 px | −0.424 px | 1,631 px |
| 234 | 29.16 px | −1.740 px | 1,423 px |

The estimated length changed by **208 pixels in one thirtieth of a second**. The projection amplified errors in precisely the quantity I trusted least. [See the full numerical trial.](report-assets/experiments/trial.txt)

## 6. The turn that made letters appear

I stopped trying to locate the tip in the room. I wanted to know when it went **up and down within a letter**. The angle varied slowly as your hand moved across the page, with smaller, faster changes superimposed on it. I subtracted a smoothed version of the slope and used the difference as a first estimate of vertical movement.

I initially applied that displacement in the wrong direction when projecting back onto the stripe. The camera faced you, so moving up the page meant moving down the image. Correcting that sign gave me the following plot.

![First tilt-based traces showing loops and arches emerging from the continuous path](report-assets/sim.png)

*The three pairs use different amounts of smoothing and vertical scaling. Compare the first-line loop near frame 265 with its flattened counterpart in the fixed-length plot. The long lines between clusters still include travel through the air.*

### Cut the continuous path into gestures

I went back to the [frame table](report-assets/experiments/tab.txt) and used the sound and reversals of direction to pick candidate stroke boundaries. An early sketch of the second line had separate intervals for the bowl and descender of the **g**. I later plotted them together. Both **t** candidates kept two intervals each.

![Early segmented estimates with frame numbers and red dots at the beginnings of strokes](report-assets/strokes.png)

*Left column, first line. Right column, second line. Each row is a different calculation. The blue numbers identify video frames. The red dots now mark stroke starts. I laid the groups out with even gaps, so the spacing no longer represents the page.*

The most useful part of this step was seeing the same group change shape under different assumptions. If a loop survived all four rows, it deserved more attention than a hook that appeared in just one.

### Let the cap contribute again

The next version added the cap height and sideways movement. I centred each input within each stroke. This is the calculation in [tune.py](report-assets/experiments/tune.py), in slightly more descriptive notation.

```text
Δvalue = value in this frame − average over this stroke

vertical movement = −B × Δslope + C × Δcrossing + D × Δcap height
horizontal position = −(crossing + (assumed row + vertical movement − 470) × slope)
```

The assumed row sets the baseline in image pixels. The weights were trial settings. Increasing **B** stretches changes in tilt. **C** lets sideways movement affect the apparent height. **D** adds the cap's movement. I varied them to see which details were stable.

![Second set of segmented traces with cap height contributing to the estimate](report-assets/st2.png)

*The two humps in the middle of the second line are much easier to pick out here. The first-line s changes from a kink to a long downstroke depending on the settings.*

By the end of the second line the cap had almost disappeared at the left edge. I looked for another reference on the thumb and in the pen's shadow. These two frames show why I dropped the cap contribution for the final groups.

| Frame 450 · 15.00 s | Frame 561 · 18.70 s |
| --- | --- |
| ![Black cap still visible in front of the wrist](report-assets/frames/hand450.jpg) | ![The cap has passed the left edge, leaving the thumb and barrel](report-assets/frames/hand561.jpg) |

I varied the weights with position across the page and used a different approximate writing row for each line. In the last two groups I set the cap weight to zero. Here are the four final variants.

![Four variants of the final hand-tuned model, with artificial gaps between gestures](report-assets/tune.png)

*The first e, the round o and the two humps of the m are especially persistent. The t crossbars float away because centring each stroke separately loses where the second stroke sat relative to the first.*

## 7. Reading the two lines

The shapes suggested several possible readings. At one point the six groups on the first line looked enough like **London** to be worth checking. The separate short stroke after the first downstroke and the loop at the start of the second group made **t** followed by **e** more convincing. The second line supplied the strongest clue. It had a descending loop, an **e**, a round loop, two humps, another **e** and a crossed stem.

![Original timeline with tentative readings tensor and geomety](pen-motion.png)

*This is the chart from my first answer. The purple line and green bars come from the measurements. I assigned the letters and shaded intervals by hand. The question mark on the s and the seven groups on line two are both original.*

| Line | Gesture | Frames | What I used |
| --- | --- | --- | --- |
| 1 | t | 131–138, 148–151 | Tall motion, pause, short sideways stroke |
| 1 | e | 164–176 | Small loop turning into an open sweep |
| 1 | n | 191–213 | Down, back up and over a shoulder |
| 1 | s? | 225–244 | Two changes of direction, with a particularly unreliable end |
| 1 | o | 260–271 | A nearly closed loop |
| 1 | r | 282–306 | A rise like the n, then a shoulder that trails off |
| 2 | g | 333–366 | A bowl followed by a long return below it |
| 2 | e | 384–399 | The opening loop again |
| 2 | o | 413–426 | Another compact loop |
| 2 | m | 437–467 | Two successive arches |
| 2 | e | 483–498 | A third version of the e |
| 2 | t | 511–523, 532–536 | Another long stroke and a separate short one |
| 2 | y | 548–572 | A dip, a rise and a large looping finish |

These are the original timeline windows. The final shape plot stops the **s** at 240 and the **r** at 304. I let the timeline run a few frames longer to include the last audible bursts. Changing a boundary by two frames matters when a whole letter takes twelve.

[Replay any of these 13 groups one frame at a time](report.html#replay) and switch between the fixed-length and tilt estimates.

### A dozen frames inside one o

Here is a compact extract from [tab.py](report-assets/experiments/tab.py). The coordinates are the visible cap boundary in the crop. Every hash represents roughly a tenth of a unit of the scratch signal.

```text
frame    time    tilt    cap x   cap y    scratch
 260     8.67   24.5°     134     320    #
 261     8.70   25.0°     143     321    ##
 262     8.73   26.0°     148     326    #####
 263     8.77   27.2°     147     330    ##########
 264     8.80   27.9°     139     333    ###############
 265     8.83   28.2°     122     334    ##############
 266     8.87   27.7°     109     332    ##########
 267     8.90   26.8°     107     327    ######
 268     8.93   25.9°     112     323    #####
 269     8.97   25.1°     121     319    ######
 270     9.00   24.7°     133     318    ######################
 271     9.03   24.9°     137     319    #################
```

The cap went right, down, left and back up. At frame 270 it was within a couple of pixels of its starting position, just as the scratching became loud again. Five seconds later, I found a similar movement on the second line.

![Two overlaid traces of the candidate o gestures and their scratch levels](report-assets/two-loops.png)

*I made this overlay after the first answer. The two intervals contain 12 and 14 frames. I stretched them to the same duration and subtracted their starting angles. Each dot is a video frame.*

What stands out is the timing. In each case the tilt rises about 3½ degrees, the sound dips, and there's another burst as the angle comes back down. That was much more useful than asking whether either estimated outline looked perfectly round.

## 8. The last second

By now I had a plausible phrase and one awkward detail. After the second **t**, there was only one group left. I went through frames 545–574, five frames per row.

![Thirty consecutive frames showing the pen moving through the final flourish](report-assets/last.jpg)

*The pen comes back into view as the hand sweeps left in the fifth row, then accelerates out of the crop in the sixth. The tail is the loudest part of the writing.*

The [late stripe measurements](report-assets/experiments/wr.txt) tell their own story. At frame 564, 380 samples supported the width estimate. Two frames later there were 46. By frame 567 there were none. I could identify a big returning gesture, but I couldn't justify splitting it into two letters.

That left **ten[s?]or** and **geomety**. I recognised the familiar mathematical phrase and supplied the missing **r** in my answer. The chart kept the discrepancy.

## The photograph

The [photograph you sent afterwards](report-assets/notebook.jpg) reads **tensor** on the first line and **geomety** on the second. There is a clear space between the **t** and **y**. The missing **r** was missing on the page, too.

For this comparison I took the first of the four original settings in `tune.py` and kept its frame boundaries. Separately, I counted connected patches of purple ink in the photograph, discarded specks smaller than 251 pixels and sorted the remaining patches left to right on each line. There were six on the first and seven on the second.

![All thirteen estimated gestures above the actual ink measurements from the notebook](report-assets/motion-and-ink.png)

*Teal is the motion estimate. Purple is the distribution of ink pixels in the later photo. I centred and scaled each shape separately, preserving its proportions. The photograph was never used to tune the estimates.*

The comparison changed how I read the result. The **m** has two distinct humps in both versions. The first **o** nearly closes. Both **t** estimates find two strokes but miss where they cross. The **s** is barely recognisable in isolation. Context carried some of the reading.

**The motion chart preserved a spelling detail that I corrected in my answer.**

## Inside the working directory

The original work lived in `/tmp/pen.QkAr3dL`. The files here are local copies. The [experiment archive](report-assets/experiments.zip) includes the scripts, small measurement arrays, terminal output and [replay instructions](report-assets/experiments/README.md). The 1.4 GB frame cache can be rebuilt from the recording.

| Experiment | Source and working material |
| --- | --- |
| Read the video and sample colours | [Frame reader](report-assets/experiments/read.py) · [First masks](report-assets/experiments/inspect1.py) · [Pixel readings](report-assets/experiments/inspect1.txt) |
| Fit the barrel and cap | [Stripe fitter](report-assets/experiments/fit1.py) · [Weak fits](report-assets/experiments/fit1.txt) · [Cap and audio](report-assets/experiments/cap.py) · [Diagnostic plots](report-assets/experiments/plot.py) |
| Search for marks on the pen | [Strip sampler](report-assets/experiments/strip.py) · [Raw brightness stack](report-assets/strprof.png) · [Profile comparison](report-assets/experiments/prof.py) · [Detail enhancement](report-assets/experiments/det.py) |
| Explore depth | [Page ruling](report-assets/experiments/geo.py) · [ASCII cross-sections](report-assets/experiments/wprof.txt) · [Width fits](report-assets/experiments/widths.py) · [Perspective trial](report-assets/experiments/trial.py) |
| Compare paths and boundaries | [Fixed lengths](report-assets/experiments/rough.py) · [Tilt model](report-assets/experiments/simple.py) · [Two assumed writing rows](report-assets/experiments/reg.txt) · [Frame table](report-assets/experiments/tab.txt) |
| Separate and adjust strokes | [First groups](report-assets/experiments/strokes.py) · [Cap correction](report-assets/experiments/st2.py) · [Position-dependent weights](report-assets/experiments/tune.py) · [Final chart](report-assets/experiments/evidence.py) |
| Check the interpretation afterwards | [Two loops](report-assets/experiments/compare_o.py) · [Five audio bands](report-assets/experiments/bands.py) · [Ink comparison](report-assets/experiments/validation.py) |

The [contact sheets and remaining frames](report-assets/gallery.md) include every original crop, hand study, mask and plot, with both versions of the texture experiments. To start experimenting, run `python tab.py 260 271` in the extracted folder, then try `python tab.py 413 426`. Those two short tables are enough to see the repeated gesture.
