---
title: "Instructor guide"
---

## Before the school

1. Test a fresh fork of [the student branch][student] on `cmslpc-el9`.
   Follow [Setup]({{ '/setup.html' | relative_url }}) from each login shell.
   Test Jupyter, a proxy, the Coffea image, a small job and the separate
   Combine environment. Repeat with a second facilitator's account.
2. Confirm the EOS location for this edition. The school area is
   `/store/user/cmsdas/2027/long_exercises/`. The existing notebooks refer
   to different years for the test files, the older skim example uses 2024
   and [the production list][fileset] still uses 2021. Verify the actual
   files, names and access before changing the URLs. Regenerate the
   reference output if the inputs or processor change.
3. Compare the student and facilitator versions of `ttgamma/processor.py`.
   The student checkout has three incomplete expressions that prevent
   imports. The setup page explains how to keep all exercise tasks open
   while making the module parse.
4. Verify the four bundled practice templates with the statistics group.
   Test that your chosen Combine environment provides `combineCards.py`,
   `combineTool.py`, `plotImpacts.py` and `plot1DScan.py`. Check that
   the fit recovers the injected signal and that the scan crosses 2ΔNLL = 1
   on both sides.
5. Arrange one complete set of group outputs for participants whose jobs
   run late. Keep practice files distinct from the data used for the final fit.

## Run the parallel sessions

Start with the [analysis introduction][slides], [Coffea slides][coffea-slides]
and a live edit of the first notebook. Ask students to predict the effect of
one electron cut before rerunning the plot.

| Team | Starting point | Review before combining |
| --- | --- | --- |
| Three students on objects and systematics | `FIXME 1a` and `4` | ID cuts, cleaning, tag threshold, weights and jet shifts |
| Three students on events and histograms | `FIXME 1b`, `2a`, `2b` and `3` | Cutflow, jet triplets, photon origins and axis names |
| Four students with the Statistics short exercise | `RootFiles/*_dummy.root` and `Fitting/data_card.txt` | Four channels, shared nuisance names, closure and impact ranking |

The schedule is an estimate for reading all episodes in sequence.
Have the first two groups agree on variable and mask names, then merge
their changes for a joint development run. Assign the sample groups
before submitting. The statistics group can fit the practice files
at the same time. Rejoin for the production fit and final presentation.

## Things to check during the exercise

- The notebook uses `electron_pt` in the first processor and `ele_pt`
  in the second. A KeyError may be a stale notebook variable.
- The saved development notebook includes an old axis comparison and
  a failed interactive read. Judge fresh output using the same samples,
  chunk limits and ordered systematic labels.
- The exporter creates `puWeight` and a single `btagWeight` variation
  pair. It constructs a `Q2Scale` envelope for M3 alone. Never request
  missing shapes when building the cards.
- The input `Fitting/diffNuisances.py` is a historical Python 2 script.
  Use the Combine copy or inspect `fit_s` in ROOT.
- Before interpreting data, have the teams explain which control
  distribution constrains each rate and check that no practice files
  remain in the combined model.

## Version history and credits

This lesson adapts the LPC TTGamma long exercise maintained by Raghav
Kansal and Kelci Mohrman. The earlier facilitators were Kelci Mohrman
(University of Florida), Garvita Agarwal (Notre Dame), Ruchi Chudasama
(University of Alabama), Honor Hare (University of Rochester), Lingqiang He
(Purdue), Aniket Khanal (Carnegie Mellon) and Eddie McGrady (Notre Dame).

The earlier setup built Combine v8.1.0 and CombineHarvester in
`CMSSW_10_2_13` inside `cmssw-el7`. Episode 7 uses the
[precompiled CVMFS environment](https://cms-analysis.github.io/HiggsAnalysis-CombinedLimit/latest/)
for the EL9 workflow. Record the actual software versions used in class
when comparing fit results between editions.

{% include links.md %}
