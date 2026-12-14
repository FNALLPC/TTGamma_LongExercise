---
title: "Fitting Procedure"
---

In this analysis, we will run a simultaneous fit to obtain corrections on the photon purity, the rate of misidentified electrons, and the signal strength of the signal process. The fit is being done using the HiggsCombine framework (combine), already used in the statistics short exercise. The combine documentation can be found [here](https://cms-analysis.github.io/HiggsAnalysis-CombinedLimit/part3/nonstandard/). To set up combine run the following steps in your **nobackup** area on LPC in a clean session (ideally just establish a new connection). Then run the following steps:

~~~bash
source /cvmfs/cms.cern.ch/cmsset_default.sh
cmssw-el7 -p --bind `readlink $HOME` --bind `readlink -f ${HOME}/nobackup/` --bind /uscms_data --bind /cvmfs -- /bin/bash -l

cmsrel CMSSW_10_2_13
cd CMSSW_10_2_13/src
cmsenv
git clone https://github.com/cms-analysis/HiggsAnalysis-CombinedLimit.git HiggsAnalysis/CombinedLimit
cd HiggsAnalysis/CombinedLimit
git fetch origin
git checkout v8.1.0
scramv1 b clean # always make a clean build
scramv1 b

cd $CMSSW_BASE/src
wget https://raw.githubusercontent.com/cms-analysis/CombineHarvester/master/CombineTools/scripts/sparse-checkout-https.sh; source sparse-checkout-https.sh
scram b -j 8
~~~

Remember that you need to enable the CMS environment every time you reconnect to lpc by doing

~~~bash
source /cvmfs/cms.cern.ch/cmsset_default.sh
cmssw-el7 -p --bind `readlink $HOME` --bind `readlink -f ${HOME}/nobackup/` --bind /uscms_data --bind /cvmfs -- /bin/bash -l
export SCRAM_ARCH=slc7_amd64_gcc700
cd CMSSW_10_2_13/src
cmsenv
~~~

A helpful shortcut: you can copy/paste these lines into a script called setup.sh and run the following every time you start a new session:

~~~bash
source setup.sh
~~~

In order to allow simultaneous development of the coffea code and the fit we provide dummy inputs to start with, located in RootFiles. Ultimately, you need to convert the coffea histograms into ROOT histograms (most CMS fitting tools use ROOT). The conversion is done in save_to_root.py while in the singularity container. Take a minute to read through the code to understand how the different categories and processes are grouped together.

The code creates four root files for different dedicated regions, each of which we will need to prepare a datacard for:

- M3 distributions in the signal (ttgamma) enriched region (to make data_card_m3.txt)
- Photon charged isolation distribution to constrain the nonprompt and fake photon rate (to make data_card_chIso.txt)
- Invariant mass of photon and electron to obtain the electron-&gt;photon mis-identification rate (to make data_card_misidEle.txt)
- Invariant mass of photon and muon to better constrain Wgamma and Zgamma backgrounds (to make data_card_Vgamma.txt)

As a start, have a look into the different files in RootFiles, e.g. root -l RootFiles /M3_Output_dummy.root. What histograms do you see? Do the different processes / groups make sense to you? Also look at the shapes of the histograms, either by drawing them or by opening a TBrowser. Later on you will also create plots from the pre-fit histograms.

For each of the regions we have to build a combine data card that looks roughly like this:

~~~text
imax 1  number of channels
jmax *  number of backgrounds
kmax *  number of nuisance parameters (sources of systematic uncertainty)

shapes * * ../RootFiles/M3_Output_dummy.root  $PROCESS $PROCESS_$SYSTEMATIC

------------
bin             bin1
observation     -1
------------
bin                 bin1        bin1        bin1        bin1        bin1        bin1
process             ttgamma     MisID       NonPrompt   WG          ZG          other
process             0           1           2           3           4           5
rate                -1          -1          -1          -1          -1          -1

dummy_sig lnN       1.2         -           -           -           -           -
dummy_bkg lnN       -           1.15        1.15        1.15        1.15        1.15
dummy_all lnN       1.05        1.05        1.05        1.05        1.05        1.05
dummy_shape shape   1           1           1           1           1           1

* autoMCStats 0 1 1

------------
~~~

A similar data card can be found in Fitting/data_card.txt. The card contains a pointer to the root files with the histograms, a definition of the signal and background processes, as well as the nuisances and rate parameters.

The fit can be run with the following command

~~~bash
combine -M FitDiagnostics data_card.txt --expectSignal 1 -t -1
~~~

which should return a value for the signal strength of the ttgamma process, which is the parameter of interest in this fit.

The `dummy_*` rows are placeholders for the systematic uncertainties. While we can specify simple systematic uncertainties as shown in the example, we obtained more precise estimates of the actual systematic uncertainties by producing alternative histograms which are contained in the root files. Instead of defining a fixed uncertainty of e.g. 20% like dummy_sig we can e.g. use the alternative histogram for the pileup systematic uncertainty.

~~~text
pileup shape      1.          1.          1.          1.          1.          1.
~~~

Because the pileup modeling affects all the processes we add a 1. for each column, otherwise - switches off a systematic for the given process. Systematic uncertainties can be scaled up or down by modifying the value, e.g. to 2 in order to double the systematic uncertainty. Careful: the name of the nuisances has to match the histogram names in the root file. The example above expects histograms with `_pileupUp` and `_pileupDown` for every process. Make sure you find the right histograms in the root files!

<a id="systematic-uncertainties"></a>

Numerous sources of systematic uncertainty need to be considered for the analysis, each of which needing a nuisance parameter definition in each datacard:

| Systematic | Explanation |
| --- | --- |
| Luminosity | The total luminosity of the 2016 dataset used here is measured with 1.2% uncertainty |
| Electron Efficiency | Variations on the electron trigger, identification, and reconstruction efficiency scale factors |
| Muon Efficiency | Variations on the electron trigger, identification, and reconstruction efficiency scale factors |
| Pileup | Variation of the pileup reweighting based on a 1 sigma variation in the total inelastic cross section |
| JER | Uncertainty in the jet energy resolution smearing applied to jet momentum |
| JES | Uncertainty in the jet energy scale corrections applied to jet momentum |
| b-tagging (heavy) | Uncertainty in the b-tagging scale factors for heavy-flavor jets |
| b-tagging (light) | Uncertainty in the b-tagging scale factors for light-flavor jets |
| Q2 scale | Weights to estimate effect of renormalization and factorization scale choice in simulation |
| ISR | Weights to estimate the effect of increasing/decreasing the scale of the initial state radiation |
| FSR | Weights to estimate the effect of increasing/decreasing the scale of the final state radiation |
| PDF | Uncertainty in the parameters of the parton distribution function |

See [Systematics](../04-histograms/index.html#systematics) for the jet and weight variations.

## Photon Purity Region

Photons are divided into four categories:

1. Genuine(real prompt photon)
2. misidentified electrons(electron misidentified as photon)
3. hadronic(photons originating from hadronic activity)
4. fake(photons not matching with simulation).

Genuine photons and misidentified electrons will tend not to be surrounded by hadronic activity (isolated), while non-prompt photons from the hadronic photon or hadronic fake categories will tend to be less isolated.

Genuine and misidentified electrons are classified as prompt photons, while photons from hadronic activity and fake photons are considered (non-prompt) background. We use a variable that can discriminate between events with prompt photon and events with background photons in order to constrain the non-prompt and fake photon rate. In this analysis, we will be using the charge isolation (<em>ChIso</em>) variable. The <em>ChIso</em> variable is defined as the sum of the pT of all charged hadrons spatially separated from the photon candidate by &#x2206;R = 0.3. A fit to the photon isolation is used to measure this quantity, which can discriminate between the prompt photons expected from signal and the nonprompt photons from the tt background.

We can use a similar data card as before, but exchanging the input root file to use the charged isolation histograms.

Note: the ChIso variable can not separate the V+Gamma background from tt+gamma events. Can you think why this is the case?

## MisID Electrons

Due to detector effects, the track corresponding to an electron can be missed, causing the electron to be mis-identified as a photon. To estimate the contribution to our analysis from misidentified electrons, we look at the process Z-&gt;ee(e-&gt;gamma), where one of the electrons from the Z decay gets reconstructed as a photon. This results in a peak in the invariant mass distribution of (electron and gamma) in 0 btag control region. The other processes will have a flatter distribution. A fit of invariant (e+gamma) mass is used to extract the misidentified electrons scale factor and applied to MC simulation.

We can use a similar data card as before, but exchanging the input root file to use the MisID electron histograms.

## V+Gamma normalization

A fit of invariant (muon+gamma) mass is used to better constrain the rate of the W+Gamma and Z+Gamma processes (together referred to as V+Gamma). Take a look at the distributions of this variable for each process. Can you think why this variable is a good choice to constrain the rate of these processes?

We can use a similar data card as before, but exchanging the input root file to use the MisID muon histograms.
