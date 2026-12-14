---
title: "Reconstruct the top and classify photons"
teaching: 15
exercises: 30
questions:
  - "Which three jets best represent the hadronic top candidate?"
objectives:
  - "Compute M3 and the electron–photon and muon–photon invariant masses."
  - "Use generator matching to separate four photon origins in simulation."
keypoints:
  - "M3 is the invariant mass of the triplet with the highest vector-sum transverse momentum."
  - "The generator match classifies the photon independently of the name of its simulated sample."
---

Continue in [`ttgamma/processor.py`][processor] and use the interactive
cells in [the development notebook][dev] to test the expressions.

## FIXME 2a — choose a jet triplet

A hadronic top decay gives a b quark and two quarks from the W. Extra jets
make the assignment ambiguous. The analysis uses **M3** to test for a
hadronic top without imposing a mass close to the value we hope to see.

First try two electrons from the same collection and an electron and a
muon from two different collections. The first operation avoids duplicate
pairs. The second forms every cross-collection pair in the same event.

~~~python
di_ele = ak.combinations(events.Electron, 2, fields=["first", "second"])
mass_ee = (di_ele.first + di_ele.second).mass
highest = ak.argmax(mass_ee, axis=-1, keepdims=True)
print(mass_ee[highest][:5])

pairs = ak.cartesian({"mu": events.Muon, "ele": events.Electron})
print((pairs.mu + pairs.ele).mass[:5])
~~~

Adapt the first example to jets. Change the quantity used for ranking.

1. Use `ak.combinations(tightJet, 3)` to form unique triplets within each
   event. Four jets give four triplets. Five jets give ten.
2. Add the three jet four-vectors. Save both `.pt` and `.mass` of the sum.
   Adding three scalar pT values would lose information about direction.
3. Use `ak.argmax` along the combinations axis to find the index of the
   largest triplet pT in each event. Apply that index to the **mass** array.
   Keep one list per event, including an empty list for fewer than three jets.

> ## Challenge — test the indexing without any files
>
> Predict the output for the three events below. Which candidate has the
> largest mass in the first event? Does that candidate set M3?
>
> ~~~python
> import awkward as ak
> pt = ak.Array([[65, 110, 80, 40], [], [55]])
> mass = ak.Array([[190, 171, 165, 211], [], [158]])
> idx = ak.argmax(pt, axis=1)
> print(mass[ak.singletons(idx)].to_list())
> ~~~
>
> > ## Expected result
> >
> > `[[171], [], [158]]`. The 211 GeV candidate has the lowest pT.
> > `ak.singletons` makes each index refer to its own event and turns
> > the missing index into an empty list. Keep this structure until the
> > event selection has been applied.
> {: .solution}
{: .challenge}

## Reconstruct the lepton–photon mass

The processor assigns the photon zero mass and charge for four-vector
addition. Use `ak.firsts` to pick the leading object in each collection.
Read the `egammaMass` example and implement `mugammaMass` in the same way.
A missing lepton or photon can give `None`. The relevant channel mask
removes these events before filling.

In the zero-tag electron sample, an electron from a Z decay can be
reconstructed as a photon. What feature would that produce in the
electron–photon mass? Look for it again in the prefit plots.

## FIXME 2b — recover the origin of a photon

NanoAOD stores the match index in `Photon_genPartIdx`. Coffea uses it
to expose the corresponding generator particle as `events.Photon.matched_gen`.
In `categorizeGenPhoton`, inspect `matchedPho`, `matchedEle` and
`hadronicParent`. The supplied history calculation uses the largest
absolute PDG identifier in the generator chain. Use the processor's
`maxParent > 25` test here. The overlap removal earlier has a different
purpose and a different threshold.

| Category | Meaning in simulation | Group in the fit |
| --- | --- | --- |
| 1 | Matched photon without a hadronic parent | Prompt, split by process |
| 2 | Matched electron or positron | `MisID` |
| 3 | Matched photon with a hadronic parent | `NonPrompt` |
| 4 | Remaining candidate, including an unmatched object | `NonPrompt` |

> ## Checkpoint
>
> Build the four boolean masks before evaluating the integer expression
> at the end of the function. Check that a selected photon has exactly
> one category. Test both tight and loose candidates. What would happen
> if a match were missing and you left `None` in the mask?
{: .challenge}

There is no generator truth in collision data. The processor supplies
a placeholder category for data, which you will sum over before plotting.

{% include links.md %}
