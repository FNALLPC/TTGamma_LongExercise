---
title: "Combining the regions and running a simultaneous fit"
---

We can add an unconstrained rate parameter in order for the fit to be able to determine the different background rates. For this, we add e.g. for the nonprompt rate:

~~~text
nonprompt_norm  rateParam * NonPrompt 1 [0,4]
~~~

to the data cards. Similar rate parameters should be added to every data card for the mis-identified electrons and the W+gamma and Z+gamma processes.

Once all the data cards (four in total) are set up, combine can be used to create a combined data card, e.g.

~~~bash
combineCards.py m3=data_card_m3.txt chIso=data_card_chIso.txt misidEle=data_card_misidEle.txt Vgamma=data_card_Vgamma.txt > combined.txt
~~~

We can then run combine using the combined.txt data card as input, first without looking at the observed data. In this case we will use an Asimov data set based on the expected number of events by using -t -1.

~~~bash
combine -M FitDiagnostics combined.txt --expectSignal 1 -t -1 -n .prefit-asimov --saveShapes --saveWithUncertainties
~~~

If there's no bias in our model we should obtain a signal strength of exactly 1.

The fitted values of the rate parameters can be obtained using the diffNuisances.py script. If all your rate parameters have "norm" in their name, we can filter out just the rate parameters using grep.

~~~bash
python diffNuisances.py fitDiagnostics.prefit-asimov.root --all --abs | grep norm
~~~

The resulting table shows the name, prefit range, background-only fit (not interesting for this analysis) and signal+background fit results. What are the fit results for the rate parameters of the different processes? Do they make sense?

It is often useful to examine in detail the effects the systematic uncertainties have on the signal strength measurement. This is often referred to as calculating the "impact" of each uncertainty. What this means is to determine the shift in the signal strength, with respect to the best-fit, that is induced if a given nuisance parameter is shifted by its +/- 1 sigma post-fit uncertainty values. If the signal strength shifts a lot, it tells us that it has a strong dependency on this systematic uncertainty. (For more information on impact plots, see [here](https://cms-analysis.github.io/HiggsAnalysis-CombinedLimit/part5/longexercise/#b-nuisance-parameter-impacts)).

~~~bash
text2workspace.py combined.txt -m 125
combineTool.py -M Impacts -d combined.root -m 125 -t -1 --expectSignal 1 --doInitialFit --robustFit 1 --rMin -10 --rMax 10
combineTool.py -M Impacts -d combined.root -m 125 -t -1 --expectSignal 1 --robustFit 1 --doFits --parallel 4 --rMin -10 --rMax 10
combineTool.py -M Impacts -d combined.root -m 125 -o impacts.json
plotImpacts.py -i impacts.json -o impacts
~~~

We again use the -t -1 option. The plots are stored as impacts.pdf, and are sorted from highest to lowest impact.
