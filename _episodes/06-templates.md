---
title: "Compare data and build templates"
teaching: 15
exercises: 45
questions:
  - "Which distributions separate prompt photons, electrons and nonprompt backgrounds?"
objectives:
  - "Compare data and simulation by photon origin and by physics process."
  - "Export and validate the four ROOT inputs to the likelihood fit."
keypoints:
  - "Choose the nominal simulation slice before drawing a central prediction."
  - "The exporter groups photons by origin, then splits prompt photons by process."
---

## Point the notebooks at your production

Edit the eight `util.load` paths at the top of [`save_to_root.py`][export]
to match the actual files in `Outputs/`. The dates in the starter script
are examples. Keep the seven simulation files in `outputMC` and the data
file in `outputData`.

Open [`MakePrefitFigures.ipynb`][prefit] from the repository root. It
imports those two dictionaries from `save_to_root`. Restart the kernel
if you edit the paths after importing. Grouping the datasets changes
`outputMC`, so re-run from the import when repeating that step.

## Read the plots

Run the `photon_pt` example. Select `nominal` in simulation and combine
the two lepton flavors. In data sum over the placeholder category and
the single `noweight` slice. Draw the same events twice, first grouped
by photon origin and then by simulated process.

> ## Challenge — plot photon η
>
> Reproduce the two comparisons for `photon_eta`. Remove the pT-specific
> variable binning and log scale. Which part of the detector determines
> the edges of the distribution?
>
> > ## A starting point
> >
> > ~~~python
> > h = getHisto("photon_eta")[{"lepFlavor": sum, "systematic": "nominal"}]
> > h = GroupBy(h, "category", "category", groupingCategory)
> > data = outputDataHist["photon_eta"][
> >     {"lepFlavor": sum, "category": sum, "systematic": sum}
> > ]
> > plotWithRatio(h[{"dataset": sum}], data, overlay="category", leg="right")
> > plotWithRatio(h[{"category": sum}], data, overlay="dataset", leg="right")
> > ~~~
> >
> > The photon selection restricts candidates to the barrel,
> > abs(η) < 1.4442. Inspect underflow and overflow if other bins are empty.
> {: .solution}
{: .challenge}

Now compare `M3` by lepton flavor, inspect the charged isolation tail,
and repeat the final mass plot with `"muon"` in place of `"electron"` in
**both** data and simulation. Record which background dominates each
control sample and where the prediction misses the data.

## Convert to ROOT

Run this from the repository root in the Coffea environment. The exporter
recreates the four output files. Save a separate copy first if you are
comparing several analyses.

~~~bash
python save_to_root.py
~~~

| Fit channel | File in `RootFiles/` | Distribution and purpose |
| --- | --- | --- |
| `m3` | `M3_Output.root` | 50–550 GeV triplet mass for the signal |
| `misidEle` | `MisID_Output_electron.root` | 40–200 GeV electron–photon mass to constrain electron misidentification |
| `Vgamma` | `MisID_Output_muon.root` | 40–200 GeV muon–photon mass to constrain prompt Wγ and Zγ |
| `chIso` | `Isolation_Output.root` | 1.15–10 GeV charged isolation sideband for nonprompt photons |

For simulations, category 2 becomes `MisID` and categories 3 and 4 become
`NonPrompt` across all datasets. Only the prompt category is split into
`ttgamma`, `WG`, `ZG` and `other`. Each file also has `data_obs`.

Use this check in a notebook cell. Inspect the nominal integrals and
make sure that each process has the observation's bin edges.

~~~python
from pathlib import Path
import numpy as np
import uproot

files = ["M3_Output.root", "MisID_Output_electron.root",
         "MisID_Output_muon.root", "Isolation_Output.root"]
processes = ["ttgamma", "MisID", "NonPrompt", "WG", "ZG", "other"]
for name in files:
    with uproot.open(Path("RootFiles") / name) as f:
        observed = f["data_obs"]
        print(name, "observed", observed.values().sum())
        for process in processes:
            h = f[process]
            np.testing.assert_allclose(h.axis().edges(), observed.axis().edges())
            assert np.isfinite(h.values()).all()
            print(process, h.values().sum())
~~~

> ## Checkpoint
>
> Locate `ttgamma_JESUp` and `ttgamma_JESDown`. For `m3`, find the two
> `ttgamma_Q2Scale` shapes as well. The exporter constructs the envelope
> from six renormalized signal variations for M3 only. Check the available
> keys before adding a shape uncertainty to another channel.
{: .checklist}

{% include links.md %}
