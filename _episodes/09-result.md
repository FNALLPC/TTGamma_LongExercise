---
title: "Extraction of ttgamma scale factor"
---

A likelihood scan vs the ttgamma signal strength can be produced with

~~~bash
text2workspace.py combined.txt -m 125
combine combined.root -M MultiDimFit --algo grid --points 100 --setParameterRanges r=0,2 -m 125 -t -1 --expectSignal 1
plot1DScan.py higgsCombineTest.MultiDimFit.mH125.root
~~~

Again, this is using the Asimov data set. Once we are convinced that the fit model is solid we can fully "unblind" the analysis, and remove the -t -1 option to look at the final result.

The final result is obtained by applying the signal strength to the theoretical cross section, which can be found in ttgamma/utils/crossSections.py. Don't forget to propagate the uncertainties!

&#45;&#45; Main.RaghavKansal - 2024-12-18

&#45;&#45; Main.KelciAnnMohrman - 2025-12-17
