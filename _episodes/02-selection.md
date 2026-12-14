---
title: "Select objects and events"
teaching: 20
exercises: 55
questions:
  - "Which events enter the signal and background samples?"
objectives:
  - "Implement the four object selections and separate overlapping objects."
  - "Combine trigger, lepton, jet and photon masks with PackedSelection."
keypoints:
  - "An object mask has one value per particle. A PackedSelection mask has one value per event."
  - "The tag count separates the signal selection from the lepton–photon control samples."
---

Open [`ttgamma/processor.py`][processor] in the Jupyter editor and
[`TTGammaProcessorDevelopment.ipynb`][dev] beside it. Work on **FIXME 1a
and 1b**. You can test expressions in the notebook while other functions
remain incomplete. Save your changes to the Python file as you go.

## Inspect the test events

Run the imports and `fileset` definition. Skip the full processor call for
now and go to **Accessing Arrays Interactively**. Read a small slice from
the first sample. The [NanoEventsFactory mapping](https://coffea-hep.readthedocs.io/en/v2025.9.0/api/coffea.nanoevents.NanoEventsFactory.html)
tells Coffea to read the `Events` tree.

~~~python
dataset = "TTGamma_SingleLept"
fname = fileset[dataset][0]
events = NanoEventsFactory.from_root(
    {fname: "Events"}, schemaclass=NanoAODSchema,
    entry_stop=1000, metadata={"dataset": dataset}, mode="eager",
).events()
print(events.HLT.fields)
print(events.Jet.fields)
~~~

Check that you see `IsoMu24`, `IsoTkMu24` and `Ele27_WPTight_Gsf` in
`events.HLT`. The fileset already points to remote files. There is no
separate copy step in this notebook.

## FIXME 1a — build the object collections

Use parentheses around each comparison. Combine element-wise conditions
with `&`, `|` and `~`. Keep the supplied loose lepton definitions. They
exclude tight leptons so you can veto an *additional* lepton.

| Collection | Kinematic cuts | Other requirements |
| --- | --- | --- |
| Tight muon | pT > 30 GeV, abs(η) < 2.4 | `tightId` and `pfRelIso04_all < 0.15` |
| Tight electron | pT > 35 GeV, abs(η) < 2.1 | `cutBased >= 4` and the supplied gap, dxy and dz masks |
| Tight photon | pT > 20 GeV, abs(η) < 1.4442 | `photonSelect` and medium `photonID` |
| Loose photon | Same photon kinematics | `photonSelect` and `photonID_NoChIso` |
| Selected jet | pT > 30 GeV, abs(η) < 2.4 | Medium `jetId` bit and all three jet cleaning masks |
| Tagged jet | Subset of selected jets | `btagDeepB > 0.6321` for the 2016 DeepCSV working point |

Trace the cleaning masks in `process_shift`. Photons must be separated
from tight leptons by ΔR > 0.4. Jets must also be that far from tight
leptons and tight photons. Use the corrected `jets` collection for the
jet selection, then attach the `btagged` flag to `tightJet`.

> ## Challenge — remove one cut
>
> Could you obtain the loose photon collection by inverting the full
> medium ID? Find the bit pair for charged hadron isolation in
> `vidNestedWPBitmap`. Predict whether a tight photon can be loose too.
>
> > ## Check your reasoning
> >
> > The pair starting at bit 8 holds the charged isolation decision.
> > `photonID_NoChIso` retains the other six decisions. A tight photon
> > can also pass this selection. Inverting the whole ID would admit
> > candidates that fail other cuts, including shower shape.
> {: .solution}
{: .challenge}

## FIXME 1b — select one lepton

Try a small [PackedSelection](https://coffea-hep.readthedocs.io/en/latest/api/coffea.analysis_tools.PackedSelection.html)
before editing the processor. Each position represents the same event
across all three masks.

~~~python
import numpy as np
from coffea.analysis_tools import PackedSelection

selector = PackedSelection()
selector.add("cut1", np.array([1, 0, 0, 1, 1, 0, 1, 1, 0], dtype=bool))
selector.add("cut2", np.array([1, 1, 0, 0, 1, 0, 1, 1, 1], dtype=bool))
selector.add("cut3", np.array([1, 1, 0, 1, 0, 0, 1, 1, 1], dtype=bool))
print(np.flatnonzero(selector.all("cut1", "cut3")))
~~~

You should find events 0, 3, 6 and 7. Predict which one disappears if
you also require `cut2`.

Add each named cut to `selection` using a boolean array of length
`len(events)`. Follow the existing `oneMuon` example. Keep
`passGenOverlapRemoval` in both channels. It removes events in inclusive
simulated samples that would otherwise also be represented by the
dedicated photon samples.

| Channel | Trigger | Exactly one tight | Vetoes |
| --- | --- | --- | --- |
| `muSel` | `IsoMu24` or `IsoTkMu24` | Muon | Tight electrons and all additional loose leptons |
| `eleSel` | `Ele27_WPTight_Gsf` | Electron | Tight muons and all additional loose leptons |

Use the spellings in `muon_cat` and build the analogous `ele_cat`.
Define `jetSel_3j0b` alongside `jetSel_4j1b`. Add `zeroPho` and
`onePho` for zero and one tight photon, and `loosePho` for exactly
one loose photon.

> ## Challenge — classify three events
>
> Each event passes the overlap, trigger and lepton requirements, with one
> tight photon. Assign events with (jets, tags) of (4, 1), (4, 0) and
> (3, 1) to `jetSel_4j1b`, `jetSel_3j0b` or neither.
>
> > ## Check your assignments
> >
> > (4, 1) passes the signal jet selection. (4, 0) passes the control
> > selection because it accepts **at least** three jets. (3, 1) fails
> > both. Check the jet count with `ak.num` and the tag count with
> > `ak.sum(tightJet.btagged, axis=-1)`.
> {: .solution}
{: .challenge}

Before moving on, compare the number of events with one tight muon
before and after the loose-lepton veto. The second count can only stay
the same or decrease. Keep the counts as the beginning of your cutflow.

{% include links.md %}
