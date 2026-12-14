---
title: "Measure the TTGamma cross section"
teaching: 10
exercises: 20
questions:
  - "What cross section and uncertainty follow from the fitted signal strength?"
objectives:
  - "Compare prefit and postfit distributions in all four channels."
  - "Convert a fitted multiplier and its asymmetric interval into picobarns."
keypoints:
  - "Keep expected and observed results separate, including their plots."
  - "Multiply both endpoints of the signal-strength interval by the matching reference cross section."
---

## Review the expected result first

In the Coffea Jupyter session, open [`MakePostfitFigures.ipynb`][postfit]
from the repository root. It reads `Fitting/fitDiagnostics.prefit-asimov.root`.
The `inputshapes` cell reads the original ROOT files to recover the physical
bin edges. If you are still practising, use the corresponding `_dummy.root`
files there too.

Run the cells defining the processes, bin edges and labels. Choose
`channel = "m3"` and plot `shapes_prefit`. Change `shapetype` to
`"shapes_fit_s"` and rerun the drawing cell for the signal-plus-background
fit. Repeat for `chIso`, `misidEle` and `Vgamma`. Give the stack a
consistent color for each process if you enable the optional color list.

> ## Before looking at the observed signal strength
>
> Confirm that the group has replaced every dummy input and placeholder
> nuisance, regenerated `combined.root` and passed the expected fit checks
> with the production samples. Agree on the selection, model and
> uncertainty treatment with your facilitators first.
{: .caution}

## Fit the observed data

In `Fitting/`, use the same workspace and omit the Asimov options.
Keep the `.observed` suffix so that the expected results remain available.

~~~bash
combine -M FitDiagnostics combined.root -m 125 -n .observed \
  --saveShapes --saveWithUncertainties
combine -M MultiDimFit combined.root -m 125 --algo grid --points 100 \
  --setParameterRanges r=0,2 -n .observed
plot1DScan.py higgsCombine.observed.MultiDimFit.mH125.root -o scan_observed
~~~

Check convergence again. Set the notebook input to
`Fitting/fitDiagnostics.observed.root`. Compare the data-to-prediction
ratio and uncertainty band before and after the fit. Flag empty prediction
bins before interpreting any ratios. Describe one disagreement that
improves and one feature the fit cannot resolve.

## Convert the result to a cross section

The signal-strength parameter `r` multiplies the expected signal.
For the three signal samples grouped by [`save_to_root.py`][export],
look up their cross sections in [`ttgamma/utils/crossSections.py`][xsec].
The supplied cross sections already include the common scale factor.

~~~python
from ttgamma.utils.crossSections import crossSections

signal = ["TTGamma_SingleLept", "TTGamma_Dilepton", "TTGamma_Hadronic"]
sigma_ref = sum(crossSections[name] for name in signal)
print(f"{sigma_ref:.2f} pb")

def cross_section(best, lower, upper):
    """Return the central value and the sizes of the lower and upper errors in pb."""
    return (best * sigma_ref, (best - lower) * sigma_ref, (upper - best) * sigma_ref)
~~~

For this checkout the sum is **15.19 pb**. Call `cross_section` with the
best-fit `r` and the two **endpoints** from your scan. For example, an
illustrative interval of 0.9 to 1.2 around 1.0 would give 15.19 pb with
a lower error of 1.52 pb and an upper error of 3.04 pb. Replace these
example values with your own fit.

This converts the fit uncertainty treating the reference as fixed.
State the generator phase space and signal definition with your result.
If you also quote a theory uncertainty, identify its source and check
for contributions already included as nuisances. A fiducial published
result may use a different phase space.

> ## Present your measurement
>
> Report the expected and observed signal strengths, the measured cross
> section with units and uncertainties, and the fitted background rates.
> Show one control-region comparison, the M3 plot, your scan and the
> largest impacts. Explain which observation gives you the most confidence
> in the background model and what you would test next.
{: .challenge}

{% include links.md %}
