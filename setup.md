---
title: "Setup"
---

You need a Fermilab account with LPC access, the CMS credentials from the
pre-exercises, and a browser on your laptop. The examples use Python, Awkward
Array and Coffea on EL9. Use a separate shell for Combine in the fitting episode.

## Fork the analysis repository

On GitHub, [fork the TTGamma repository](https://github.com/{{ site.repository }}/fork)
into your account. Include the `{{ site.student_branch }}` branch. If it
isn't the default, clear the option to copy only the default branch.
Use your own GitHub username for `GITHUB_USER` below. Your Fermilab
login may be different.

## Connect from your laptop

Follow the [LPC connection guide](https://www.uscms.org/uscms_at_work/computing/getstarted/uaf.shtml)
if you need to configure Kerberos or remote access. Replace `USERNAME` with
your Fermilab username. Choose an unused port and use it throughout.

~~~bash
kinit USERNAME@FNAL.GOV
ssh -L 8888:127.0.0.1:8888 USERNAME@cmslpc-el9.fnal.gov
~~~

## Prepare a working copy on the LPC

Check your login shell with `echo $0`. Start from a fresh session,
without loading a CMSSW release or LCG view. In **Bash**, use the first
block below. In **tcsh**, use the second block instead. The bind path
makes the work area available to the container.

~~~bash
export APPTAINER_BINDPATH=/uscms_data
~~~

~~~tcsh
setenv APPTAINER_BINDPATH /uscms_data
~~~

The following commands work in either shell. Check your proxy before
reading [LPC EOS](https://www.uscms.org/uscms_at_work/computing/LPC/usingEOSAtLPC.shtml).
If it is still valid, you can skip `voms-proxy-init`.

~~~bash
voms-proxy-init -voms cms
voms-proxy-info -timeleft
mkdir -p ~/nobackup/cmsdas/LongExercise
cd ~/nobackup/cmsdas/LongExercise
git clone --branch {{ site.student_branch }} https://github.com/GITHUB_USER/TTGamma_LongExercise.git
cd TTGamma_LongExercise
git remote add upstream https://github.com/{{ site.repository }}.git
git branch --show-current
git remote -v
~~~

Clone once. On later logins, return to
`~/nobackup/cmsdas/LongExercise/TTGamma_LongExercise`.
All relative paths in this lesson start there unless a step changes directory.

> ## Which samples should I use?
>
> These instructions follow the [`{{ site.student_branch }}` checkout][student].
> The dates in the test paths refer to school directories. The data come from
> the 2016 run. Use the URLs in the notebooks and [skim list][fileset] unless
> your facilitators have confirmed a replacement. Changing the year alone
> can point to a missing file.
{: .callout}

## Start the Coffea environment

Run the [lpcjobqueue bootstrap](https://github.com/CoffeaTeam/lpcjobqueue#installation)
once **inside the checkout**. It creates `shell` and local configuration
files. Inspect the downloaded script before running it.

~~~bash
curl -fsSLO https://raw.githubusercontent.com/CoffeaTeam/lpcjobqueue/main/bootstrap.sh
less bootstrap.sh
bash bootstrap.sh
~~~

On each login, check your proxy on the host, return to the checkout
and start the same Coffea image. The launcher mounts the checkout at
`/srv` and starts Bash for either login shell.

~~~bash
./shell {{ site.coffea_image }}
~~~

Check the environment before starting a notebook. The analysis imports
the local `ttgamma` directory directly.

~~~bash
python -c 'import awkward, coffea, hist, lpcjobqueue, mplhep, uproot, XRootD; from coffea.processor import Runner; print(coffea.__version__)'
jupyter --version
~~~

## Make the starter file importable

The student checkout deliberately leaves tasks in [`ttgamma/processor.py`][processor].
Even the first notebook imports that file through `ttgamma/__init__.py`.
If you see a `SyntaxError`, look for two unfinished assignments in
`categorizeGenPhoton` and an empty jet index inside `process_shift`.
For a fresh checkout, put a literal Python ellipsis (`...`) into each
empty expression. Keep the surrounding indentation and the `FIXME` comments.

~~~python
# In categorizeGenPhoton
isMisIDele = ...  # FIXME 2b
isHadFake = ...   # FIXME 2b

# In process_shift, replace the entire empty jets[ ] expression
tightJet = jets[...]  # FIXME 1a
~~~

These temporary edits only allow imports. Complete the actual definitions
in episodes 2 and 3 before running the processor. Leave any completed work intact.

~~~bash
python -m py_compile ttgamma/processor.py
python -c 'from ttgamma.utils.crossSections import lumis; print(lumis[2016])'
jupyter lab --no-browser --ip=127.0.0.1 --port=8888 --ServerApp.port_retries=0
~~~

The second command should print `35860.0`. Open the `127.0.0.1` URL that
Jupyter prints in your laptop browser. Keep the terminal open and keep
the token private. If the port is busy, reconnect with another port in both
the tunnel and Jupyter commands.

## Test the first file

Open [`TTGammaCoffeaExercises.ipynb`][intro] in Jupyter. Run this check
in a new cell. It reads the tree metadata before you process any events.

~~~python
import uproot

test_file = "root://cmseos.fnal.gov//store/user/cmsdas/2021/long_exercises/TTGamma/TestFiles/TTGamma_1l.root"
with uproot.open(test_file) as sample:
    print(sample["Events"].num_entries)
    print(sample["hEvents"].values())
~~~

A positive entry count and a normalization histogram mean you can continue.
If access fails, check the proxy on the host, the filename and the XRootD
module in the kernel. Ask a facilitator about the sample location if a
valid proxy still gives a missing file.

## Reconnect and share changes

After disconnecting, reopen the SSH tunnel, return to the checkout, renew
your proxy if needed, and repeat `./shell` and `jupyter lab` with the same
image and port. In JupyterLab, **File → New → Terminal** opens a terminal
for Coffea commands. A second SSH session is useful for Git or Combine.

Use a host shell outside the container for Git. The clone already created
the local `{{ site.student_branch }}` branch. Check it before committing.
Stage only the source files you changed. For example, the processor group
can share its completed selections as follows.

~~~bash
git status --short --branch
git diff -- ttgamma/processor.py
git add ttgamma/processor.py
git diff --cached
git commit -m "Implement lepton and photon selections"
git push -u origin {{ site.student_branch }}
~~~

If GitHub denies write access to FNALLPC, check `git remote -v`. The
`origin` URL should point to your fork. To correct an HTTPS remote, use
`git remote set-url origin https://github.com/GITHUB_USER/TTGamma_LongExercise.git`.
Use [GitHub authentication](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
for HTTPS or your existing SSH configuration.

On GitHub choose **Pull requests → New pull request → Compare across forks**.
Set the base to `{{ site.repository }}` and the head to your fork, both on
`{{ site.student_branch }}`. Review the diff for unintended outputs, then
open the pull request for your group's changes. Coordinate with the
other group before submitting overlapping edits to the processor.

[Start the Coffea exercise]({{ '/01-coffea/index.html' | relative_url }})

{% include links.md %}
