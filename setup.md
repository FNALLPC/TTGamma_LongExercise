---
title: "Setting up the code"
---

The code base for this analysis is available on github: <https://github.com/FNALLPC/TTGamma_LongExercise/tree/main2026>.

1\. Go to github and fork the <https://github.com/FNALLPC/TTGamma_LongExercise> repository under your account

2\. Connect to the LPC with a port forward to access the jupyter lab server. Replace xxx with your favorite 3 digit number:

~~~bash
kinit USERNAME@FNAL.GOV
ssh USERNAME@cmslpc-el9.fnal.gov -L 8xxx:localhost:8xxx
~~~

3\. Create a working directory (using your nobackup area is probably best for this exercise) and clone your forked repository:

~~~bash
cd nobackup
git clone https://github.com/USERNAME/TTGamma_LongExercise.git
cd TTGamma_LongExercise
git checkout students2026
~~~

4\. Set up the lpcjobqueue environment needed for the analysis, which is based on the "coffea-dask" singularity image. You can follow <https://github.com/CoffeaTeam/lpcjobqueue#installation> (also copied below)

~~~bash
curl -OL https://raw.githubusercontent.com/CoffeaTeam/lpcjobqueue/main/bootstrap.sh
bash bootstrap.sh
rm bootstrap.sh
~~~

This creates the shell executable in your working area, which starts a singularity shell with all the needed software pre-installed.

5\. To access the environment, run:

~~~bash
./shell coffeateam/coffea-dask-almalinux9:2025.9.0-py3.10
~~~

6\. Within the singularity shell, open a jupyter lab using the same xxx number as before:

~~~bash
jupyter lab --no-browser --port 8xxx
~~~

There should be a link like `http://localhost:8xxx/?token=...` displayed in the output that you should paste that into your browser. This completes the setup, most of which only needs to be run once. If you log out or get disconnected, you can return to this state by doing step 2, changing to your working area, and then doing steps 5, and 6.

You can edit the python source code files for the exercise either within juypter or from a separate LPC ssh terminal. To run the code you'll need to be inside the singularity shell (run ./shell from another LPC ssh terminal) or inside the jupyter lab ("New-&gt;Terminal" from the lab "Launcher" tab).

`APPTAINER_BINDPATH=/uscms_data/,`

## Making a PR

**Set up a Github Personal Access Token if you have not already**: <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens>

Open a different terminal, ssh to the LPC and inside your repository, but **don't** enter the shell. Follow these commands:

**First time only**:

~~~bash
git switch -c students2026
~~~

After that:

~~~bash
git add .
git commit -m "commit message"
git push origin students2026
~~~

**Some students may see this error message:**

~~~text
ERROR: Permission to FNALLPC/TTGamma_LongExercise.git denied to username.
fatal: Could not read from remote repository.
~~~

In this case, do:

~~~bash
git remote set-url origin git@github.com:<USERNAME>/TTGamma_LongExercise.git
~~~

On Github:

1. Pull Request &rarr; New Pull Request
2. Select the "students2026" branch on **both** your repository and the FNALLPC repository
3. Create Pull request

## Data and simulation used for the analysis

The data and simulation used in the analysis are skimmed [NanoAOD ntuples](https://twiki.cern.ch/twiki/bin/view/CMSPublic/WorkBookNanoAOD). These are centrally produced NanoAOD samples, with triggers and event filters applied, and a reduced number of branches saved.

The samples you are using can be found on eos: `/store/user/cmsdas/2024/long_exercises/TTGamma/Skims`

Open one of the files interactively to look at the information stored in NanoAOD:

~~~text
Singularity> python
...
>>> import uproot
>>> f = uproot.open("root://cmseos.fnal.gov//store/user/cmsdas/2024/long_exercises/TTGamma/Skims/TTGamma_SingleLept_2016_skim.root")
>>> f.keys()
...
>>> f["Events"].show()
...
~~~
