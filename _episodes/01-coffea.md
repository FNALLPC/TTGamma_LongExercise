---
title: "Explore NanoAOD with Coffea"
teaching: 15
exercises: 30
questions:
  - "Can lepton momentum alone distinguish tt̄γ from inclusive tt̄?"
objectives:
  - "Use an object mask and an event mask on jagged NanoAOD collections."
  - "Compare the predicted yields and the normalized shapes for two samples."
keypoints:
  - "Select objects within each event before counting them with ak.num."
  - "A density plot removes the overall normalization. A yield plot retains it."
---

Work in [`TTGammaCoffeaExercises.ipynb`][intro]. Run the import cell and
the cell that opens `TTGamma_1l.root`. Use the first few events to see why
a list of particles and a list of events need different masks.

~~~python
print(events.fields)
print(events.Muon.fields)
print(events.Electron.fields)
print(events.Muon.pt[:5])
print(ak.num(events.Muon)[:5])
~~~

The outer list has one entry per collision. Each inner list holds the
particles in that collision, including an empty list if there were none.
Compare `events.Muon.pt > 30` with `ak.num(events.Muon) == 1`. Which one
can you use to filter an entire event?

## Inspect a skim

The full analysis uses centrally produced NanoAOD files that have been
skimmed with triggers and event filters and a reduced set of branches.
The previous exercise used the following 2024 EOS directory. Compare its
contents with the [runner's fileset][fileset], which currently points at
the 2021 skim directory. Run this example with the path confirmed by
your facilitators.

~~~python
import uproot

base = "root://cmseos.fnal.gov//store/user/cmsdas/2024/long_exercises/TTGamma/Skims"
with uproot.open(f"{base}/TTGamma_SingleLept_2016_skim.root") as sample:
    print(sample.keys())
    sample["Events"].show()
~~~

Find the branch for the relative muon isolation and the one for
photon generator matching. Which of these do you expect in data?

## Fill a histogram per sample

Find `TTGammaCutflow.process`. Follow the tight muons through their object
selection, the requirement of exactly one muon, and `ak.flatten` at fill
time. The processor returns a dictionary keyed by dataset. The runner
combines these dictionaries across chunks.

> ## Challenge — complete the electron plot
>
> Check the electron selection in the starter cell. Try adding the tight
> electron ID requirement `cutBased >= 4`. Keep events with one selected
> electron and zero selected muons. Find the key used for the electron
> histogram in the returned dictionary.
>
> Run the class definition, the `processor.Runner` cell for `TTGamma` and
> `TTbar`, and the cross-section normalization cell. Overlay the two
> electron distributions on the empty lower panel of the muon plot.
>
> > ## Check your plot
> >
> > In the first processor the key is `electron_pt`. Add these lines to
> > the plotting cell after the muon legend.
> >
> > ~~~python
> > for sample in ("TTGamma", "TTbar"):
> >     output[sample]["electron_pt"].plot1d(ax=ax2, label=sample)
> > ax2.legend()
> > ~~~
> >
> > The later weights example uses a different key, `ele_pt`.
> {: .solution}
{: .challenge}

## Compare shapes and yields

For each simulated sample the notebook multiplies the histogram by
`cross section × luminosity / signed input count`. Check the values in
[`crossSections.py`][xsec]. The input count is the difference between bins
at indices 2 and 0 in `hEvents`, summed over input files. Re-running the
normalization cell on the same output scales it a second time. Re-run the
processor first if you change the selection.

Plot the same histograms with `density=True`. The notebook's normalized
muon plot gives a useful comparison.

![The two normalized muon spectra nearly coincide above the 30 GeV threshold.]({{ '/fig/muon-pt.png' | relative_url }})
*The test samples have similar muon momentum shapes. How different were their yields?*

## Change one weight at a time

Run the `TTGammaWeights` section. It looks up the electron identification
scale factor in bins of η and transverse momentum, then multiplies the
factors within each event. The runner replaces `output`, so save your
first plots before continuing.

![Electron momentum histograms with no weight, nominal scale factors, and the two ID shifts.]({{ '/fig/electron-weights.png' | relative_url }})
*The unweighted spectrum and the three weighted predictions come from the same events.*

> ## Checkpoint
>
> Explain to a partner what `ak.prod([], axis=-1)` returns and why this is
> useful when an event has no electrons. Identify which curves represent
> the electron ID uncertainty and which comparison tests the size of the
> correction itself.
{: .discussion}

{% include links.md %}
