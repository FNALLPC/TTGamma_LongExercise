---
title: "Histogramming"
---

Note: Places in the code where you need to make changes have a comments of: **# FIXME 3**.

In this portion, you will add the histograms that are needed for the rest of the analysis.

## Creating histograms

The first step is to book the histograms in the accumulator inside the processor initializer. Examples of how this can be done can be found in the [TTGammaSelection](https://github.com/FNALLPC/TTGamma_LongExercise/blob/main2026/TTGammaCoffeaExercises.ipynb) exercise you did earlier, and in the [coffea documentation](https://coffeateam.github.io/coffea/notebooks/histograms.html).

The histograms we will be using in the analysis are:

- Photon pt
- Photon eta
- Photon charged hadron isolation
- photon/lepton invariant mass
- M3

All of the histograms will have multiple axes, beyond the specific variable listed above. Each of these should have an axis to define the dataset name of a sample, the photon category it falls into, and the lepton flavor. Additionally, for each histogram an axis to label whether it is being filled for a systematic uncertainty should be added. The advantage of this multidimensional structure is that a single histogram object can keep track of all types of variations, compared with typical way of handling this in ROOT which would involve defining separate histograms for each type of variation.

**In the processor initializer, add the missing histograms to the accumulator. The axes have already been defined for you.**

## Filling histograms

Towards the bottom of the processor, there are some missing fill commands (labelled **# FIXME 3**).

First, you will need to use the selection (the PackedSelection object defined previously) to accumulate the cuts required for filling the histograms.

Look for the section of the code with a comment **# FIXME 3**. You will need to define two cut regions: phosel and phoselLoose

The phosel selection should be for events passing either the electron or muon selection (depending on the value of the lepton variable), passing the &ge;4 jets and &ge;1 b-tag selection, and having exactly one tight photon. The phoselLoose selection should be the same, except selecting events with exactly one LOOSE photon (photons with all cuts applied, with the exception of the charge hadron isolation cut).

Using these two selection cuts, fill the photon_pt, photon_eta, M3, and photon_chIso histograms. The first three should be filled with events passing the phosel, while the photon_chIso histogram should be filled for events selected with the phoselLoose cuts. Remember to fill in values for all axes of the histograms.

Next, select events in the &ge;3-jets and exactly 0 b-tag region (phosel_3j0t_e and phosel_3j0t_mu) for use in filling the photon_lepton_mass histograms.

## Systematics

Note: Places in the code where you need to make changes have a comment of: **# FIXME 4**.

There are many sources of systematic uncertainty that effect the analysis, but they can be split into two main categories:

- Weight based systematics that change the weights used in filling a histogram
- Systematics which change the 4-momentum of the physics objects, and affect which events pass the selections.

More information about the sources of systematic uncertainty to be applied, including the definitions and recommendations of how to apply them within the Top Physics Analysis Group can be found in the TopSystematics twiki.

### Jet energy systematics

Two sources of systematic uncertainty you will consider are the jet energy resolution (JER) and jet energy scale (JES) uncertainties. The JER/JES uncertainties change the momentum of the jets based on the uncertainties in the measured energy corrections. Within coffea, a [CorrectedJetsFactory class](https://coffeateam.github.io/coffea/notebooks/applying_corrections.html#Applying-energy-scale-transformations-to-Jets) is defined which simplifies the process of applying the JER and JES corrections and their corresponding uncertainties.

The [CorrectedJetsFactory](https://github.com/CoffeaTeam/coffea/blob/master/coffea/jetmet_tools/CorrectedJetsFactory.py) has been setup for you at the top of the processor script. It is setup to apply both the jet energy scale and jet energy resolution corrections, as well as their corresponding uncertainties. The corrections are applied in the Object Selection section of the processor, by calling jet_factory.build. This applies the corrections to all of the jets and creates additional jet collections: corrected_jets.JER.down, corrected_jets.JER.up, corrected_jets.JES_jes.up, and corrected_jets.JES_jes.down. As the names suggest, these are the transformed jets with the +/-1 sigma uncertainty variations on the JER and JES applied.

For the jet systematics, the processor needs to be run separately for each variation (so that the correct jet momentum can be used). The jet systematic variation to be used is specified in this script by a 'jetSyst' argument when calling the processor. When the value of 'nominal' is used, the nominal values of the JER and JES corrections are used (ie, corrected_jets), but if a value of 'JERUp', 'JERDown', 'JESUp', or 'JESDown' is used, the code should update the jets collection with the appropriate value (for example, corrected_jets.JES_jes.down). **There is a small bug in the implementation that you can correct in the "FIXME 4" section!**

### Weight based systematics

For weight based systematic uncertainties, the selection of the objects and events remains the same, but the weight for which each event is counted is changed. This is useful for uncertainties in scale factors applied to events (where the nominal scale factor is replaced by its +/- 1 sigma variation) as well as uncertainties in MC generator variables, which can be applied as varying weights to the event.

Within coffea, special classes exist for applying scale factors from a [lookup table](https://coffeateam.github.io/coffea/notebooks/applying_corrections.html#Opening-a-root-file-and-using-it-as-a-lookup-table) and keeping track of the nominal and up/down weights. Examples of both of these were shown in the [TTGammaSelection](https://github.com/FNALLPC/TTGamma_LongExercise/blob/main2026/TTGammaCoffeaExercises.ipynb) exercise.

You will need to find and apply the scale factors and uncertainties for the pileup, electron efficiency, and muon efficiency scale factors. To start, uncomment the event weights section of the processor.

The pileup corrections apply weights to MC events in order to match the distribution of number of pileup interactions observed in data. Lookup functions have already been created for you, with names puLookup, puLookup_Up, and puLookup_Down. The lookup functions expect the arguments to be the dataset name (use the datasetFull variable), and the number of true pileup interactions (which can be accessed from the Pileup.nTrueInt branch in NanoAOD using events.Pileup.nTrueInt.

~~~python
#Find the event weights for the pileup correction
puLookup[dataset name](pileup interactions)
~~~

The nominal scale factors for the electron and muon efficiencies have already been calculated for you, but you will have to fix the implementations of the up/down variations and add them to the weights list. These are also indicated by **#FIXME 4** comments in the code.

Finally, when all systematic uncertainties have been implemented, uncomment the list of uncertainties in the Fill Histogram section of the processor, so histograms are filled for each of the variations. For weight based systematics, the systematic uncertainty name is used as an argument while calling the the weights.weight() function, to return the product of all weights (including the variation to be applied).

## Comparing the results

While developing your processor you can use the [TTGammaProcessorDevelopment](https://github.com/FNALLPC/TTGamma_LongExercise/blob/main2026/TTGammaProcessorDevelopment.ipynb) notebook to try out your changes on some test files.

An example of the expected output is saved in output_Expected.coffea. This is the output obtained when running on the test files, and can be used to compare to the results you obtain while developing the framework.
