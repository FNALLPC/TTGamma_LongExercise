---
title: "Define event variables"
---

Note: Places in the code where you need to make changes have a comments of: **# FIXME 2a** or **# FIXME 2b**. To begin, uncomment the event variable section (PART 2A in the code).

There are three variables we need to calculate for the analysis: M<sub>3</sub>, the mass of the electron and photon combination, and the mass of the muon and photon combination.

The M<sub>3</sub> variable is defined as the invariant mass of the combination of three jets that have the highest summed transverse momentum. Combinations of objects in coffea can be done via the ak.combinations(array,N) method of awkward arrays. This provides a jagged array containing all possible combinations of N objects. The "fields" keyword can be used to define names for the first and second electrons so you can access them later. Below you can find an **example** of finding the invariant mass of all combinations of two electrons:

~~~python
#find combinations of two electrons
diEle = ak.combinations(events.Electron, 2, fields=["first", "second"])
diEle_mass = (diEle.first + diEle.second).mass
~~~

A similar setup can be used to find the pt and mass of all combinations of three tight jets in the events. In events with multiple combinations (more than 3 jets), the mass of the combination with the largest pt is used. To pick out which trijet combination has the highest pt, use the ak.argmax function

~~~python
#Example showing how to get the index of the electron pair with the highest mass
highMassIdx= ak.argmax(diEle_mass, axis=-1,keepdims=True)

#This can be used as a mask:
highest_mass = diEle_mass[highMassIdx]
~~~

To find the combinations of different arrays, the ak.cartesian() method can be used. Below is an example of the invariant mass of an electron and muon

~~~python
#Find mass of the electron+muon system
muePairs = ak.cartesian({"mu":events.Muon, "ele": events.Electron})
mueMass = (muePairs.mu + muePairs.ele).mass
~~~

**Use the ak.choose and ak.cartesian methods to define the the M<sub>3</sub> and lepton-photon mass variables.**

## Photon Categorization

As described earlier, the types of backgrounds that dominate this analysis are mainly characterized based on the origin of the reconstructed photon in the event. Four categories of photons are defined:

- Genuine Photons: Reconstructed photons which are matched to a prompt generated photon
- Misidentified Photons: Reconstructed photons matched to an electron at generator level
- Hadronic Photons: Reconstructed photons which are matched to a nonprompt generated photon (photon coming from hadronic decay)
- Hadronic Fakes: A reconstructed photon which is not matched to either a generated photon or electron.

The matching of the photon to a generator level particle is done in NanoAOD, and is accessible through the Photon_genPartIdx branch of NanoAOD. In Coffea, the matched gen particle can be directly accessed using events.Photon.matched_gen. Arrays detailing whether a reconstructed photon is matched to a photon or electron are already calculated and provided for you (matchedPho and matchedEle), as well as whether photons matched to a generated photon are from hadronic decays (hadronicParent).

**You will have to edit the categorizeGenPhoton method to combine the information in the matchedPho, matchedEle, and hadronicParent variables to classify the selected photons into the four photon categories.**
