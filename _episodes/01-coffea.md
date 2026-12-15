---
title: "An introductory example of a coffea processor"
---

Before letting you work on the full analysis, let's go through a group exercise on how to implement an event selection in coffea (to see pieces that are used in the full analysis setup). For this example, we will use the Jupyter notebook [TTGammaCoffeaExercises](https://github.com/FNALLPC/TTGamma_LongExercise/blob/students2027/TTGammaCoffeaExercises.ipynb) as a skeleton. Some pieces are already there, and others you will have to fill in. This exercise will cover the following:

- Object selection (loading and selecting good muons/electrons/jets/photons/etc.)
- Event selection (selecting events with exactly one muon, N jets, etc)
- Creating and filling histograms in coffea (including having numerous axes)
- Plotting histograms
- Adding event weights, using the processor.Weights functionality
