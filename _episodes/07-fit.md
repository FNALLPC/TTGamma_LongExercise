---
title: "Build four Combine datacards"
teaching: 20
exercises: 55
questions:
  - "How do the control regions constrain the backgrounds in the signal region?"
objectives:
  - "Run a practice fit with the bundled ROOT histograms."
  - "Match the processes, nuisance names and shared background rates in four cards."
keypoints:
  - "The M3 distribution tests top purity. The sideband and zero-tag samples constrain the backgrounds."
  - "A shape nuisance needs matching Up and Down templates for every affected process."
---

The statistics group can start here as soon as the repository is cloned.
The four `*_dummy.root` files in `RootFiles/` let you test the model while
the other groups develop the processor. Switch to the files exported in
episode 6 for the final measurement.

## Start Combine in a clean login

Open another terminal on the LPC. Use a fresh Bash session outside the
Coffea shell. If your login shell is tcsh, run `bash` first. The
[Combine setup guide](https://cms-analysis.github.io/HiggsAnalysis-CombinedLimit/latest/)
provides an interactive CVMFS environment with Combine and CombineHarvester.
Repeat this setup when you reconnect.

~~~bash
cd ~/nobackup/cmsdas/LongExercise/TTGamma_LongExercise
source /cvmfs/cms.cern.ch/cat/combine_env.sh
command -v combine combineCards.py text2workspace.py combineTool.py
root -l -n RootFiles/M3_Output_dummy.root
~~~

At the ROOT prompt list the histograms, compare the signal and background
shapes, and exit. You can also inspect these files with Uproot in Jupyter.

~~~cpp
_file0->ls();
_file0->Get<TH1>("ttgamma")->Draw("hist");
_file0->Get<TH1>("NonPrompt")->Draw("hist same");
.q
~~~

## Read the example card

Change to `Fitting/` and stay there for all Combine commands.
Open [`data_card.txt`][card]. The `shapes` path is relative to this
directory. The following lines summarize the practice model.

~~~text
imax 1
jmax *
kmax *
shapes * * ../RootFiles/M3_Output_dummy.root $PROCESS $PROCESS_$SYSTEMATIC
------------
bin           bin1
observation   -1
------------
bin           bin1     bin1   bin1       bin1  bin1  bin1
process       ttgamma  MisID  NonPrompt  WG    ZG    other
process       0        1      2          3     4     5
rate          -1       -1     -1         -1    -1    -1
------------
dummy_sig lnN 1.2      -      -          -     -     -
dummy_bkg lnN -        1.15   1.15       1.15  1.15  1.15
dummy_all lnN 1.05     1.05   1.05       1.05  1.05  1.05
* autoMCStats 0 1 1
~~~

The signal has process number 0. Positive numbers identify backgrounds.
The `-1` entries instruct Combine to take yields from the histograms.
`lnN` describes a multiplicative normalization uncertainty.
`autoMCStats` accounts for the finite simulated sample sizes.

~~~bash
cd Fitting
combine -M FitDiagnostics data_card.txt --expectSignal 1 -t -1 -n .practice
~~~

This uses an **Asimov** sample, the model's expected bin contents with
signal strength `r = 1`. Locate the fitted value of `r` and its interval.
Save the result for comparison with the simultaneous fit.

## Give each channel its own card

Copy the starter card and change each `shapes` path. Use the following
mapping, preserving capitalization. Keep `_dummy` while practising and
remove it in all four paths once the analysis files are ready.

| Card in `Fitting/` | Practice input in `../RootFiles/` | What to look for |
| --- | --- | --- |
| `data_card_m3.txt` | `M3_Output_dummy.root` | A top mass peak among events with a b tag |
| `data_card_chIso.txt` | `Isolation_Output_dummy.root` | An excess of nonprompt candidates at higher charged isolation |
| `data_card_misidEle.txt` | `MisID_Output_electron_dummy.root` | A Z peak from electrons reconstructed as photons |
| `data_card_Vgamma.txt` | `MisID_Output_muon_dummy.root` | The Wγ and Zγ shapes with no b tags |

**Top purity.** A three-jet combination from a hadronic top tends to
reconstruct its mass. Compare the M3 shapes for tt̄γ, inclusive tt̄ with
a fake photon and Wγ. Which processes contain a real top quark?

**Photon purity.** Charged isolation sums the transverse momenta of charged
hadrons in a cone of ΔR < 0.3 around the photon. Hadronic photons and fakes
tend to have nearby tracks. Prompt photons and misidentified electrons
are often isolated. The high-isolation sideband helps determine the
nonprompt rate.

**Electron misidentification.** If one electron track in a Z → ee decay
is missed, the pair can look like an electron and a photon. Inspect the
zero-tag electron–photon mass distribution near the Z mass and in its
sidebands. The peak constrains `MisID`.

**Wγ and Zγ normalization.** Compare the lepton–photon masses in the two
zero-tag samples. The muon channel lacks the large electron-to-photon
Z peak and is useful for measuring the rates of the prompt backgrounds.

> ## Challenge — why use four distributions?
>
> Could a fit to photon isolation alone distinguish Wγ from tt̄γ?
> Compare the photon origin in the two processes and predict what the
> b-tag requirement will do to their relative yields.
>
> > ## Interpretation
> >
> > Both can contain a prompt isolated photon. Top decays also supply
> > b jets. The zero-tag selection enriches Wγ relative to tt̄γ, while
> > M3 helps identify the top contribution in the tagged sample.
> {: .solution}
{: .challenge}

## Replace the dummy uncertainties

Remove the `dummy_*` nuisance rows in the four copies. Keep
`* autoMCStats 0 1 1`. Read the ROOT keys before defining each shape.
For example, `puWeight` in the `ttgamma` column requires
`ttgamma_puWeightUp` and `ttgamma_puWeightDown`. A `1` uses the supplied
variation and a dash omits it for that column.

~~~text
lumi_2016 lnN    1.012  1.012  1.012  1.012  1.012  1.012
puWeight  shape  1      1      1      1      1      1
~~~

| Nuisance | Source and scope |
| --- | --- |
| `lumi_2016` | The exercise uses a 1.2% luminosity uncertainty for 2016. |
| `eleEffWeight` | Electron identification and reconstruction factors in this processor |
| `muEffWeight` | Muon identification, isolation and trigger factors |
| `puWeight` | Pileup reweighting under a change in the inelastic cross section |
| `JER` and `JES` | Jet resolution and energy scale, one shape row each |
| `btagWeight` | Tagging corrections for heavy and light flavors. The supplied exporter has one combined pair. |
| `ISR` and `FSR` | Initial- and final-state radiation scales, one row each |
| `PDF` | Parton distribution function variations |
| `Q2Scale` | Renormalization and factorization scale envelope for `ttgamma` in `m3` only |

Use the same names for the same physical source in every channel. Add a
row for each of the listed shapes with entries for the affected processes.
For the signal-only scale envelope the M3 card gets the following line.

~~~text
Q2Scale shape 1 - - - - -
~~~

## Share background normalizations

Allow the data to determine the normalization of four processes. Use
the same parameter names and ranges in all four cards so a control
sample informs the signal region. Start with a factor of one and no
Gaussian constraint on these rates.

~~~text
nonprompt_norm rateParam * NonPrompt 1 [0,4]
misIdEle_norm  rateParam * MisID     1 [0,4]
WG_norm        rateParam * WG        1 [0,4]
ZG_norm        rateParam * ZG        1 [0,4]
~~~

> ## Checkpoint
>
> Trace one parameter from the card to the histogram names. Check that
> all six process columns align and that all four `shapes` lines select
> the intended files. Keep the unedited `data_card.txt` for the practice fit.
{: .checklist}

{% include links.md %}
