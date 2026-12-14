---
layout: lesson
permalink: index.html
---

**Cross section measurement of top quark pair production with a photon**

How often does a top quark pair appear with a photon? In this long exercise
you will measure the tt̄γ signal strength in the single-lepton channel.
Use CMS data from 2016 and simulated samples to select events, estimate
backgrounds, and fit the mass of a hadronically decaying top candidate.
You will finish with a cross-section estimate and a plot that tests your model.

> ## Start here
>
> 1. [Set up Jupyter on the LPC]({{ '/setup.html' | relative_url }}) and check access to the test file.
> 2. Open [the first notebook][intro] in your working copy and follow the [first episode]({{ '/01-coffea/index.html' | relative_url }}).
> 3. Keep the [file and region reference]({{ '/reference.html' | relative_url }}) handy as you work.
{: .prereq}

## What counts as signal?

One W boson from the top pair decays to a charged lepton and a neutrino.
The other decays to two quarks. With the two b quarks and an isolated
photon, that gives us a target of one electron or muon, one photon,
at least four jets and at least one b tag.

Other processes such as Wγ and Zγ produce prompt photons too. An electron
can look like a photon, and a jet can contain photons from hadron decays
or mimic a photon. We use control samples enriched in these backgrounds
to find out how much of the signal sample they can explain. The exercise uses
**35.86 fb⁻¹** of integrated luminosity. The [published CMS analysis][paper]
uses a larger data set and provides context for the selection.

## Work as an analysis team

Start together with the [TTGamma introduction][slides], the [Coffea
slides][coffea-slides] and episode 1. Then split into three groups.
The fitting group can begin immediately with the supplied practice files.

| Group | First tasks | Hand off to the team |
| --- | --- | --- |
| Objects and systematics (3 people) | Episodes 2 and 4, `FIXME 1a` and `4` | Selected objects, corrected jets and weight variations |
| Events and histograms (3 people) | Episodes 2–4, `FIXME 1b`, `2a`, `2b` and `3` | Event masks, reconstructed variables and filled histograms |
| Likelihood and fitting (4 people from the Statistics short exercise) | [Episode 7]({{ '/07-fit/index.html' | relative_url }}) onward | Four datacards, a simultaneous fit and its diagnostics |

Review the processor changes together before running the full samples.
Replace the practice inputs with your group's ROOT files and meet again to
report the cross section and its uncertainty.

## CMSDAS at the LPC

**Lead contacts** are Santosh Bhandari and Andrew Wildridge.
**Facilitators** are Richa Sharma, Juan Duarte, Elliott Kauffman and Andrew Melo.

[Lesson schedule](#schedule) · [School timetable]({{ site.event_url }}) · [Student repository][student] · [All episodes on one page]({{ '/aio/index.html' | relative_url }})

{% include links.md %}
