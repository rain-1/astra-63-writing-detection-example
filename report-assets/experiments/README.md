# Pen motion experiments

These are the exploratory Python scripts from the 22.47-second video, plus `compare_o.py` from the write-up. Frame numbers, offsets and edits are specific to this clip. Run commands from the extracted directory. The plotting scripts write files in that directory and replace earlier plots with the same names.

## Replay the plots from saved measurements

I used Python 3.13 with NumPy 2.5.4, SciPy 1.18.1 and Matplotlib 3.11.2. The frame extraction and tracking stages also used OpenCV headless 5.1.0.95 and FFmpeg.

```sh
python evidence.py
python compare_o.py
python tab.py 260 271
python plot.py
python rough.py
python simple.py
python strokes.py
python st2.py
python tune.py
python trial.py
```

- `motion.png` is the file called `pen-motion.png` in the writing directory. The hand-labelled frame ranges are set in stages in `strokes.py`, `st2.py`, `tune.py` and `evidence.py`. The imports carry changes to those ranges forward.
- `cap.npy` has one row per frame, indexed from zero. Its columns are stripe x at crop row 470, dx/dy, count of retained samples, signed distance to cap boundary along the stripe, boundary score, cap x, cap y, rough x, rough slope and peak index. Both pixel coordinates refer to the bottom 730 rows of the upright video. Only frames 85–572 were processed here. Some measurements fail near the frame edge.
- `str.npy` holds the rough x and slope, refined x and slope, and retained sample count.
- `audio.npy` has relative audio levels in five bands with edges at 0, 500, 2500, 5000, 9500 and 15500 Hz. Column 3, counting from zero, supplies the scratch trace.
- `widths.npy` contains fitted stripe distances, their change over 400 pixels and the number of retained samples for each side. The perspective experiment in `trial.py` uses assumed dimensions and is unstable.

## Rebuild the measurements from the original recording

To keep the saved arrays, do this in a separate copy of the extracted directory. Put the original video there as `in.mp4` or make a symlink to it. The video, raw audio, large intermediate arrays and Python packages are omitted. Allow about 2 GB for working files.

```sh
ffmpeg -i in.mp4 -vn -ar 48000 -ac 1 a.wav
python read.py
python inspect1.py
python fit1.py
python cap.py
python strip.py
python widths.py
```

Then run the plotting commands above. To reproduce the paper contrast experiment separately, use the following commands.

```sh
ffmpeg -i in.mp4 -vf "crop=1080:500:0:1420,select='eq(n,625)'" -frames:v 1 f07.png
python geo.py
```

The scripts are working notes. Some plots hide low-confidence points or use hand-set corrections. They will not automatically read another recording.

## More views from the lab notebook

Working in an extracted copy keeps the report assets unchanged. These commands use the small arrays already in the archive.

```sh
python bands.py
python reg.py
python tab.py 124 572
python validation.py /path/to/notebook.jpg
```

The last command needs OpenCV and the later photograph. In the report folder the picture is at `report-assets/notebook.jpg`. The ink comparison uses the original first setting of `tune.py` and no parameters learned from the photograph.

After decoding the recording, fitting the stripes and running `strip.py` and `widths.py`, the remaining experiments can also be replayed.

```sh
python prof.py
python det.py
python wprof.py
python wr.py
python opt.py
python last.py
```

The three texture plots from the first session used `+ fix[i]*30` in the transverse coordinate of `strip.py`. The saved code uses the later correction, `- fix[i]*30`. To reproduce the early plots in an isolated copy, run `python early_strip.py` followed by `python prof.py` and `python det.py`. Run `python strip.py` again before the other experiments. The report gallery preserves both versions side by side.

## Reading the terminal output

- `inspect1.txt` gives colour-mask percentiles and a sample scan across the pen, with channels in OpenCV blue, green, red order.
- `fit1.txt` contains the frames with fewer than 90 samples in a returned fit. A failed fit can also leave an empty row in the array.
- `tab.txt` gives time, an early 870-pixel projection, change from the last frame, angle in degrees, measured cap location, distance along the fitted line, five audio bands and a scratch bar.
- `wprof.txt` samples three positions down the barrel. Brighter characters represent stronger green-channel values.
- `wr.txt` gives the frame, right stripe spacing, its change over 400 pixels, retained samples, slope times 1000, x position and a scratch bar.
- `trial.txt` gives the frame, spacing, change in spacing, taper times 10000, projection factor, estimated length, x, y and a scratch bar.
- `reg.txt` lists the frame, horizontal projections to crop rows 1070 and 940, slope times 1000, cap x, cap y, cap distance and a scratch bar.

The early trial projections are diagnostic guesses. The numbers in these text files were regenerated from the scripts for the expanded report. The original measurements and frame choices were preserved.

## Interactive edition

`python export_replay.py` in this directory produces `replay.json`. It evaluates eight model variants over the final shape windows. The HTML uses this data for the replay. The timeline includes a few extra frames at the end of two groups, as described in the report.

To rebuild the offline edition in the full report folder, put the new JSON in `report-assets/reader/`. Run `python report-assets/reader/render.py` from the report folder with markdown-it-py and beautifulsoup4 installed. This renders both Markdown files and updates the experiments archive. The archive alone is sufficient for the computational experiments, apart from the source media specified above.
