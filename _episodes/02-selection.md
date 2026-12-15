---
title: "Running the ttgamma analysis"
---

The analysis includes selection and histogramming step (as you learned in the previous introductory example) and the likelihood fitting step.

## Selection and histograms

The first step in the analysis though is to setup our analysis code, which will select our events and produce the necessary histograms. The analysis is implemented in coffea. As you saw previously, selection and histogramming are implemented in a processor function. A skeleton of the processor is provided for you, in [ttgamma/processor.py](https://github.com/FNALLPC/TTGamma_LongExercise/blob/students2027/ttgamma/processor.py).

Take a few minutes to familiarize yourself with the code.

The processor can be run with the [TTGammaProcessorDevelopment.ipynb](https://github.com/FNALLPC/TTGamma_LongExercise/blob/students2027/TTGammaProcessorDevelopment.ipynb) notebook. This notebook is setup to run on a small number of files, and is useful for developing the processor. Note that this notebook also has a section to interactively open a file and look at the arrays. This can be very useful for debugging and understanding what is happening with the Coffea code.

Try running the processor.

Your task will be to add the required pieces to complete the analysis:

- Implementing the cuts to select only the objects and events we want to consider.
- Defining the event variables we want to use in our analysis
- Defining and filling histograms of variables
- Implementing systematic uncertainties, and producing the histograms with up and down uncertainty variations.

### Object and Event Selection

Note: Places in the code where you need to make changes have a comment of: **# FIXME 1a** or **# FIXME 1b**

The selection can be split into two pieces:

- Selecting the physics objects to be considered in the analysis (electrons, muons, jets, photons) which pass the kinematic and identification cuts
- Selecting events based on the presence of good objects and event level cuts (passing triggers, correct number of leptons, jets, b-tags, and photons)

#### Object selection

Parts of the code that need to be implemented by you are identified by an **# FIXME 1a** comment. Comments describe the cuts that need to be implemented, and the specific locations where code needs to be filled in have been replaced by dummy data.

**You will need to add selection cuts for muons, electrons, jets, and photons, as well as create the tight muons/electrons/jets/photons arrays based on these selection cuts to be used in the rest of the analysis.**

#### Event selection

Next, to implement the event selection, start by uncommenting the code in the Event Selection section

The event selection makes use of the PackedSelection class ( [documentation](https://coffea-hep.readthedocs.io/en/latest/api/coffea.analysis_tools.PackedSelection.html)). This is a convenient way to combine masks of multiple selection cuts (picking and choosing which to apply). For each selection, the mask is added to the PackedSelection object:

~~~python
from coffea.analysis_tools import PackedSelection
selector = PackedSelection()

#add cuts to selection
cut1_selection = [True, False, False, True, True, False, True, True, False]
selector.add('cut1', cut1_selection)
cut2_selection = [True, True, False, False, True, False, True, True, True]
selector.add('cut2', cut2_selection)
cut3_selection = [True, True, False, True, False, False, True, True, True]
selector.add('cut3', cut3_selection)
~~~

To combine the outputs of multiple cut masks, provide the list of the names of the cuts to be applied the all method of the PackedSelection object, for example:

~~~python
selector.all('cut1', 'cut3')
~~~

This will create a mask for events passing cuts 1 & 3.

**You will need to implement the parts of the event selection required. Follow the instructions in the comments to add the required cuts. Similar to the object selection, the lines where the code needs to be updated have "# FIXME 1b" in the comments after them, and the code replaced with some placeholder**
