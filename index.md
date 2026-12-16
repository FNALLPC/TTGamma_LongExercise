---
layout: "lesson"
permalink: "index.html"
title: "Cross section measurement of top quark pair production with a photon"
---

## General remarks on the exercise

It's fun and educational!

> ## Objective
>
> - Students will learn basic analysis techniques used in many analyses of LHC data
> - Students will measure the cross section of standard model production of a top quark pair and photon
> - Students will learn to perform an analysis in a columnar analysis framework, specifically [coffea](https://github.com/scikit-hep/coffea)
{: .objectives}

### Long exercise structure

The long exercise will be separated into a few separate parts

- During the first parallel session, we will have a quick introductory talk describing some basic concepts behind the analysis, and a talk introducing Coffea. Then as a group, we will go over how to implement selections within the coffea framework. This will include adding object selections, event level selections, filling histograms, and applying weights. This will teach students how to perform basic analysis tasks.
- Students will be split into groups to perform separate tasks required for the measurement:
    - Object selection and systematics (Random 3)
    - Event selection and histograms (Random 3)
    - Likelihood model preparation and fitting (4 students who did the Statistics short exercise)
- Finally, the results will be combined into a single fit, extracting a cross section and uncertainty for tt+gamma production.

### Facilitators

Santosh Bhandari (_Purdue University_), Andrew Wildridge (_Fermilab_), Richa Sharma (_Fermilab_), Juan Duarte (_Purdue University_), Elliott Kauffman (_Princeton University_), Andrew Melo, Wesley Terrill (_University at Buffalo_)

## Introduction

We will be measuring the cross section for tt+gamma production in the semileptonic final state. In the semileptonic final state, one of the top quarks decays leptonically, and the other decays hadronically, leaving a signature of a lepton (either an electron or muon), 4 jets (two of which came from b-quarks), and a photon.

The background to tt+gamma production can be broadly grouped into three categories

- Events from physics processes with a prompt photon, not including a top quark
- Events where the reconstructed photon is coming from hadronic decays or is fake.
- Events in which an electron is misidentified as a photon

In this analysis, we will perform fits to estimate and correct each of these backgrounds.

- A fit to the M<sub>3</sub> distribution to measure the top purity, the fraction of events in data which contain a top quark
- A fit to the isolation of the photon to measure the photon purity, the fraction of events containing real or isolated photon rather than a fake photon
- A fit to the e+gamma mass, to find a correction scale factor for the rate in Monte-Carlo of misidentifying electrons as photons

These three pieces are then combined in a final likelihood fit to measure the cross section of the tt+gamma production.
