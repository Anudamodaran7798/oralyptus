# OraLyptus

Our Hofstra team investigated how to distribute liquid more evenly across a flexible tongue patch.

**Flow analysis example** · Python · Synthetic CSV

[Project gallery](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/#project-oralyptus) · [Project brief (PDF)](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/files/oralyptus.pdf)

<img src="preview.jpg" width="640" alt="Pump and circuit tests">

I co-designed a controlled-flow tongue patch with a mechanical and bioengineering team at Hofstra. Our first prototype released too much liquid at once. We added a porous layer inside the patch to spread the flow across its outlets and compared pump flow at different motor voltages.

The project received an [honorable mention in the 2025 NIH DEBUT Challenge](https://venturewell.org/debut-2025-winners/#:~:text=OraLyptus).

## Explore the bench measurements

This new Python example illustrates a water collection experiment. All values in `example_water_trials.csv` are synthetic. The original test measurements and device firmware are outside this example.

Run `python3 flow_repeatability.py` with Python 3.9 or newer. To supply a separate CSV using the same four columns, run `python3 flow_repeatability.py my_trials.csv`.

The script computes the flow of each trial in mL/min, then gives every trial equal weight within a setup and voltage group. For example, collecting 5 mL over 30 seconds gives 10 mL/min. Sample standard deviation is undefined for a single run and appears as `n/a`.

## Limits

Total flow and repeatability do not establish how evenly fluid spreads over a surface. That would require measurements at the individual outlets. This example analyzes simulated bench data only and has no dosing or clinical use.
