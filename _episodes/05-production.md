---
title: "Running the full analysis"
---

After you have all of the pieces in place, the code can be run over the full simulation and dataset on condor using lpcjobqueue. We have developed a helper tool to do most of the work for you. Try executing

~~~bash
./runFullDataset.py -h
~~~

from within the singularity or jupyter shell to see the configuration options. At the least we will have to run on the "MCAll" and "Data" process groups. You might want to run specific MC groups separately so you can check if there are problems.

**Note**: During the exercise, we will likely need to split this up by samples between multiple people to avoid crashes!
