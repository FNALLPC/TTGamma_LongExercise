---
title: "Fill histograms and test uncertainties"
teaching: 20
exercises: 55
questions:
  - "Which uncertainties change event weights, and which can move an event between regions?"
objectives:
  - "Fill each observable with consistent selections, categories and weights."
  - "Vary scale factors and jet kinematics, then check one chunk against the reference."
keypoints:
  - "Use the same event mask for the observable, category and weight."
  - "Jet shifts require a fresh selection. Each weight variation uses the nominal objects."
---

Finish **FIXME 3 and 4** in [the processor][processor]. Keep the test
histogram `all_photon_pt` as a check of the input, before any cuts.

## FIXME 3 — book and fill the observables

Copy the axis pattern of `photon_pt` for `photon_eta` in `make_output`.
Use `eta_axis` and weighted storage so the variance survives merging.
The processor stores the dataset as the outer dictionary key. Plotting
adds a dataset axis when combining these per-sample histograms.
For each row below, also apply `eleSel` or `muSel` and label the result
with the corresponding `lepFlavor` and `systematic`.

| Output | Jet and photon selections | Quantity to fill |
| --- | --- | --- |
| `photon_pt` and `photon_eta` | `jetSel_4j1b`, `onePho` | Leading tight photon pT and η |
| `M3` | `jetSel_4j1b`, `onePho` | Selected triplet mass, flattened after masking |
| `photon_chIso` | `jetSel_4j1b`, `loosePho` | Leading loose photon charged isolation in GeV |
| `photon_lepton_mass_3j0t` | `jetSel_3j0b`, `onePho` | `gammaMasses[lepton]` |

Use `phoCategoryLoose` with `leadingPhotonLoose` and `phoCategory` with
`leadingPhoton`. Charged isolation is the relative charged isolation
times the photon pT. The histogram includes the low-isolation range.
The ROOT export takes the high-isolation sideband for the fit.

> ## Challenge — find the inconsistent fill
>
> Suppose your η histogram has the same total weight as the pT histogram
> when you include overflow, but every regular η bin is empty. Which two
> parts of the fill would you inspect first?
>
> > ## Diagnostic
> >
> > Check the axis and the value passed to `eta=`. The range is −1.5
> > to 1.5. Passing a selected photon pT above 20 GeV to this axis puts
> > every entry in overflow. Then check that all arguments use `phosel`.
> {: .solution}
{: .challenge}

## FIXME 4 — propagate the uncertainties

1. For pileup, evaluate the nominal and two shifted lookups with the
   same `datasetFull` and `events.Pileup.nTrueInt`.
2. For electrons multiply ID and reconstruction factors. For muons
   multiply ID, isolation and trigger factors. Mirror the existing upward
   variations with downward shifts, then multiply over particles per
   event. Add the results to `Weights` as `eleEffWeight` and `muEffWeight`.
3. Replace the empty string in `systList`. Include the `Up` and `Down`
   partners for `muEffWeight`, `eleEffWeight`, `puWeight`, `btagWeight`,
   `ISR`, `FSR` and `PDF`. Keep the six `Q2Scale` variations for signal.
4. Inspect the fields of `corrected_jets`. Use the two `JES_jes` shifts
   alongside the supplied jet energy resolution (JER) shifts. Select
   jets again for each shift. An event near 30 GeV can gain or lose a jet.

The [corrected jet factory](https://coffea-hep.readthedocs.io/en/latest/api/coffea.jetmet_tools.CorrectedJetsFactory.html)
runs through `jet_factory.build`. Check the `shift_syst` branches for
`JERUp`, `JERDown`, `JESUp` and `JESDown`. Each should use the matching
`.up` or `.down` collection. For a weight change, `weights.weight(weightSyst)`
replaces only that factor in the product.

Keep data at unit weight (`noweight`). For nominal simulation and shifted
jets use the central weights. The full runner handles luminosity later.

## Validate a small sample

Run the [development notebook][dev] from the top, including the
`%autoreload 2` cell. The default run uses one chunk of up to 40,000
events per sample. If you changed the chunk limit or fileset for
debugging, restore it before comparing with `output_Expected.coffea`.

![Input photon momentum on a logarithmic scale for the five development samples.]({{ '/fig/all-photon-pt.png' | relative_url }})
*The saved development plot counts all photons before selection. The samples have different high-pT tails.*

Inspect a single systematic slice before summing anything. Verify that
the selected photon and M3 yields agree when flow bins are included.

~~~python
import numpy as np

for dataset, histos in output.items():
    yields = []
    for name in ("photon_pt", "photon_eta", "M3"):
        h = histos[name][{"systematic": "nominal"}]
        yields.append(h.values(flow=True).sum())
    print(dataset, histos["EventCount"], yields)
    assert np.allclose(yields, yields[0])
~~~

Run the notebook's comparison cell, first for `photon_chIso`, then for
`M3`. The saved notebook output contains axis mismatches from an earlier
run. Re-run the cell on your own output. If it reports a mismatch,
compare the category labels and their order before comparing bin contents.

~~~python
dataset = "TTGamma_SingleLept"
for result in (output, expected):
    h = result[dataset]["photon_chIso"]
    print(h.axes.name, h.values().shape)
    print(list(h.axes["systematic"]))
~~~

> ## Before submitting jobs
>
> Confirm that the test includes nonempty selected bins, that the nominal
> yield check passes and that you can explain any remaining differences
> from the reference. A printed `Done!` alone means the loop completed.
{: .checklist}

{% include links.md %}
