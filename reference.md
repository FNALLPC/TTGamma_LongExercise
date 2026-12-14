---
layout: reference
title: "Reference"
---

## Files in the student checkout

| Task | Where to work | What you should have afterwards |
| --- | --- | --- |
| Learn Coffea | [TTGammaCoffeaExercises.ipynb][intro] | Lepton spectra and weight comparisons |
| Develop the analysis | [ttgamma/processor.py][processor] and [TTGammaProcessorDevelopment.ipynb][dev] | Tested selections and a comparison with `output_Expected.coffea` |
| Process the skims | [runFullDataset.py][runner] and [the fileset][fileset] | One output per assigned group |
| Compare predictions | [MakePrefitFigures.ipynb][prefit] | Data and simulation by photon origin and process |
| Prepare the templates | [save_to_root.py][export] | Four ROOT files in `RootFiles/` |
| Fit the signal | [Fitting/data_card.txt][card] as a starting point | A combined card, workspace, fit diagnostics, impacts and scan |
| Interpret the fit | [MakePostfitFigures.ipynb][postfit] and [crossSections.py][xsec] | Postfit distributions and a cross section in pb |

## Region definitions

Each region requires a triggered electron or muon, vetoes extra leptons
and applies the sample overlap selection.

| Channel | Jets | b tags | Photon | Observable | Main parameter |
| --- | --- | --- | --- | --- | --- |
| `m3` | ≥ 4 | ≥ 1 | One tight | M3 | `r` |
| `chIso` | ≥ 4 | ≥ 1 | One loose, use the isolation sideband | Charged isolation | `nonprompt_norm` |
| `misidEle` | ≥ 3 | 0 | One tight | Electron–photon mass | `misIdEle_norm` |
| `Vgamma` | ≥ 3 | 0 | One tight | Muon–photon mass | `WG_norm` and `ZG_norm` |

## Terms used in the fit

- **Photon purity** describes the fraction of candidates from the desired
  photon source. Isolation distinguishes a relatively isolated component
  from nonprompt backgrounds. The fit keeps misidentified electrons separate.
- **Top purity** is the fraction of selected events containing a top quark.
  A top event can contain a misidentified photon.
- **Template** means a binned prediction for a particular process and region.
- **Nuisance parameter** represents a source of uncertainty in a prediction.
  A shared parameter changes all affected channels together.
- **Asimov sample** means expected bin counts for specified parameter values,
  without random fluctuations.
- **Signal strength** is the multiplier `r` of the nominal tt̄γ prediction.
  The fitted cross section is `r × σ_ref`.

## Background reading

- [2026 TTGamma introduction][slides] and [Coffea introduction][coffea-slides]
- [CMS single-lepton measurement at 13 TeV][paper]
- [Earlier 8 TeV analysis](https://arxiv.org/abs/1706.08128),
  [analysis note AN-2015/165](https://cms.cern.ch/iCMS/jsp/db_notes/noteInfo.jsp?cmsnoteid=CMS%20AN-2015/165)
  (CMS access) and [approval talk](https://indico.cern.ch/event/568246/contributions/2297016/attachments/1332596/2008368/TTgammaSemilep_Approval_Sept13.pdf)
- [Andreas Kirchoff's thesis](https://inspirehep.net/literature/2861244), especially section 2.6

## Software guides

- [Awkward Array](https://awkward-array.org/doc/main/) and [Hist](https://hist.readthedocs.io/)
- [Coffea source](https://github.com/scikit-hep/coffea), [Coffea documentation](https://coffea-hep.readthedocs.io/),
  [NanoEventsFactory](https://coffea-hep.readthedocs.io/en/v2025.9.0/api/coffea.nanoevents.NanoEventsFactory.html)
  and [Coffea HATS](https://indico.cern.ch/event/1186883/)
- [GitHub and GitLab tutorial](https://indico.cern.ch/event/1173268/) and
  [lpcjobqueue](https://github.com/CoffeaTeam/lpcjobqueue#installation)
- [Combine setup](https://cms-analysis.github.io/HiggsAnalysis-CombinedLimit/latest/),
  [datacard conventions](https://cms-analysis.github.io/HiggsAnalysis-CombinedLimit/latest/part2/settinguptheanalysis/)
  and [fit diagnostics and nuisance impacts][combine]

{% include links.md %}
