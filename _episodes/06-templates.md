---
title: "Compare samples"
---

Whether you were able to run the "MCAll" and "Data" process groups or had to split the MC up by samples, you will need to collect the histograms of each sample into a single histogram.

Open up save_to_root.py. Update "outputMC" and "outputData" to point to your specific output files.

Open [MakePrefitFigures.ipynb](https://github.com/FNALLPC/TTGamma_LongExercise/blob/students2026/MakePrefitFigures.ipynb) and examine different histograms where all of your sample are displayed in one plot.

Study how the kinematic distribution of your signal sample differs from your background samples.

You should notice that the agreement of total MC and Data are not as good as you might wish.

Before you move on, make sure that you have run the save_to_root script either in [MakePrefitFigures.ipynb](https://github.com/FNALLPC/TTGamma_LongExercise/blob/students2026/MakePrefitFigures.ipynb) or on its own. You will need these histograms in ROOT files for the next step.
