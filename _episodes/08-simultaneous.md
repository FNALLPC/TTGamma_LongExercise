---
title: "Fit the regions and scan the likelihood"
teaching: 15
exercises: 45
questions:
  - "Can the simultaneous fit recover an injected signal and identify the largest uncertainties?"
objectives:
  - "Check the fitted signal strength and background rates on expected data."
  - "Produce an impact ranking and a one-dimensional likelihood scan."
keypoints:
  - "Use the same channel labels in combineCards.py and the postfit notebook."
  - "A successful Asimov fit recovers the injected signal within numerical precision."
---

## Combine the cards

In the Combine shell, start in `Fitting/`. Run the following once on
the practice inputs. When the production ROOT files arrive, update all
four cards, save your practice outputs separately and rebuild both the
combined card and the workspace. Keep these channel names for plotting.

~~~bash
combineCards.py m3=data_card_m3.txt chIso=data_card_chIso.txt \
  misidEle=data_card_misidEle.txt Vgamma=data_card_Vgamma.txt > combined.txt
grep '^shapes' combined.txt
text2workspace.py combined.txt -m 125 -o combined.root
combine -M FitDiagnostics combined.root -m 125 --expectSignal 1 -t -1 \
  -n .prefit-asimov --saveShapes --saveWithUncertainties
~~~

The mass argument labels the Combine workspace and output files.
`-t -1` generates expected counts. `--expectSignal 1` injects the
reference signal. Inspect the signal-plus-background fit status and
covariance quality before reading the interval. The saved shapes are
in `fitDiagnostics.prefit-asimov.root`.

## Inspect the fitted rates

Use the `diffNuisances.py` supplied by your Combine installation. The
older copy in `Fitting/` uses Python 2 syntax. In a CMSSW installation,
the corresponding command is

~~~bash
python3 "$CMSSW_BASE/src/HiggsAnalysis/CombinedLimit/test/diffNuisances.py" \
  fitDiagnostics.prefit-asimov.root --all --abs | grep norm
~~~

If the environment exposes only the Combine commands, you can read
the same signal-plus-background parameters from the ROOT file. Use
this in a Python session with PyROOT in the Combine environment.

~~~python
import ROOT

f = ROOT.TFile.Open("fitDiagnostics.prefit-asimov.root")
fit = f.Get("fit_s")
print("status", fit.status(), "covariance quality", fit.covQual())
params = fit.floatParsFinal()
for name in ("r", "nonprompt_norm", "misIdEle_norm", "WG_norm", "ZG_norm"):
    p = params.find(name)
    print(name, p.getVal(), p.getError())
f.Close()
~~~

> ## Challenge — test closure
>
> Record the fitted `r` and four rate parameters in the signal-plus-background
> fit. Are they consistent with one? Does a parameter sit at a boundary?
> Compare the uncertainty on `r` with the practice fit.
>
> > ## If the fit misses the injection
> >
> > Check the fit status, process order, duplicated nuisance names, channel
> > labels and template pairs. A single background parameter should affect
> > that process in all four channels. Identify a weakly constrained
> > parameter before interpreting an unusually wide interval.
> {: .solution}
{: .challenge}

## Rank nuisance parameters

An impact measures how much the best-fit signal strength moves when
one nuisance is displaced by a postfit standard deviation and the
other free parameters are refitted. Run the [Combine impacts procedure][combine]
on the same expected sample. The individual fits can take several minutes.

~~~bash
combineTool.py -M Impacts -d combined.root -m 125 -t -1 --expectSignal 1 \
  --doInitialFit --robustFit 1 --rMin -10 --rMax 10
combineTool.py -M Impacts -d combined.root -m 125 -t -1 --expectSignal 1 \
  --doFits --robustFit 1 --parallel 4 --rMin -10 --rMax 10
combineTool.py -M Impacts -d combined.root -m 125 -o impacts.json
plotImpacts.py -i impacts.json -o impacts
~~~

Open `impacts.pdf`. Identify the three largest effects on `r`. Pick one
and trace it back to a weight, a change in jet kinematics or a free
background normalization. Which additional information could reduce it?

## Scan the likelihood

At each value of `r`, let the nuisance parameters adjust. Use an
explicit name so a later observed scan will have a separate output.

~~~bash
combine -M MultiDimFit combined.root -m 125 --algo grid --points 100 \
  --setParameterRanges r=0,2 -t -1 --expectSignal 1 -n .expected
plot1DScan.py higgsCombine.expected.MultiDimFit.mH125.root -o scan_expected
~~~

Read the minimum and the two crossings of **2ΔNLL = 1** in
`scan_expected.pdf` for the approximate one-standard-deviation interval.
If a crossing is outside the scan, widen the range and repeat. Save the
lower and upper errors separately. Compare the scan with FitDiagnostics
before moving on to the observed fit.

{% include links.md %}
