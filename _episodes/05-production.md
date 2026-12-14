---
title: "Process the full samples"
teaching: 10
exercises: 20
questions:
  - "How do you know that each sample has been processed exactly once?"
objectives:
  - "Test the command-line runner, then submit the eight groups to HTCondor."
  - "Separate partial results from complete, luminosity-scaled outputs."
keypoints:
  - "Use a separate output directory for tests with a chunk limit."
  - "The runner scales simulated histograms after merging chunks. Data keep unit weight."
---

[`runFullDataset.py`][runner] reads [`fileset2021.py`][fileset] and calls
the processor with `isMC=True` for simulation or `False` for data.
Agree on a shared set of selections and divide the groups between team members. Use **one** of the two
production routes below. Keep a record of who runs each sample.

## Test both paths

Open a terminal in the same Coffea environment as Jupyter. Check that
you are in the checkout containing your edited processor.

~~~bash
python runFullDataset.py --help
python runFullDataset.py MCTTGamma -e debug --chunksize 10000 --maxchunks 1 --outdir Checks
python runFullDataset.py Data -e debug --chunksize 10000 --maxchunks 1 --outdir Checks
~~~

Check for a saved file for each command. The debug executor runs serially.
For simulation the runner still uses the input files' full `hEvents`
counts in its normalization. A run limited to one chunk cannot predict
the full yield.

## Run distributed jobs with lpcjobqueue

From the Coffea shell, use `-e lpcjq` to start a Dask cluster on
HTCondor for your assigned group. For example, the two commands below
cover the signal and the data. Use the same command for the remaining
six simulation groups listed below. Keep the client session open until
the output is saved.

~~~bash
./runFullDataset.py -h
./runFullDataset.py MCTTGamma -e lpcjq --workers 4
./runFullDataset.py Data -e lpcjq --workers 4
~~~

A team with sufficient resources can use `MCAll` instead of the seven
simulation runs. In that case load the single `MCAll` output directly
into `outputMC` in [the export script][export]. The large run may exhaust
memory, so split it into groups if needed.

## Alternative — submit all groups with the JDL

Return to a **host** terminal on the LPC, outside the Coffea container.
Change to the same checkout, check the proxy, and open
[`submitToCondor.jdl`][condor]. It transfers `ttgamma` and launches one
job for each of these groups.

| Group | Contents |
| --- | --- |
| `MCTTGamma` | Signal in the three top decay modes |
| `MCTTbar1l` | Semileptonic and hadronic inclusive tt̄ |
| `MCTTbar2l` | Dileptonic inclusive tt̄ |
| `MCSingleTop` | Single top |
| `MCZJets` | Drell–Yan samples |
| `MCWJets` | W plus jets |
| `MCOther` | Remaining simulated samples, including Wγ and Zγ |
| `Data` | Single-electron and single-muon data |

The submission file uses a floating image tag. Set `+SingularityImage`
in your working copy to the same image that passed the interactive
tests. For the setup example the line is

~~~text
+SingularityImage = "/cvmfs/unpacked.cern.ch/registry.hub.docker.com/{{ site.coffea_image }}"
~~~

Check that `runFullDataset.py` is executable and make the log directory
before submitting. Record the cluster number.

~~~bash
voms-proxy-info -timeleft
mkdir -p condorOutputs Outputs
condor_submit submitToCondor.jdl
condor_q
~~~

Inspect the corresponding `.stdout`, `.stderr` and `.condor` files in
`condorOutputs/`. Look for a successful exit and the saved filename in
stdout. While jobs are running, you can try the
[practice fit]({{ '/07-fit/index.html' | relative_url }}) with the bundled templates.

## Collect the outputs

With lpcjobqueue, collect each person's files in one `Outputs/` directory.
The script defaults to `Outputs/`, but the submitted jobs specify
`--outdir .`. With this JDL, the returned files land in the submission
directory. List them and copy only the eight files from the successful
production into `Outputs/`. The following example assumes a fresh
directory with just one run per group.

~~~bash
ls -lh output_*_run*.coffea
cp -i output_*_run*.coffea Outputs/
~~~

For the seven-group approach, run the following in the Coffea environment. If several versions exist,
identify the correct production from the log files before selecting
a filename. Preserve other attempts separately.

~~~python
from pathlib import Path
from coffea import util

groups = ("MCTTGamma", "MCTTbar1l", "MCTTbar2l", "MCSingleTop",
          "MCZJets", "MCWJets", "MCOther", "Data")
for group in groups:
    paths = list(Path("Outputs").glob(f"output_{group}_run*.coffea"))
    assert len(paths) == 1, (group, paths)
    result = util.load(str(paths[0]))
    print(paths[0], sum(item["EventCount"] for item in result.values()))
~~~

> ## Challenge — avoid double counting
>
> A colleague has both `MCAll` and the seven simulation outputs. Can you
> merge all eight simulation files? Explain how a second copy of the same
> events would change the data-to-prediction ratio.
>
> > ## Check your choice
> >
> > `MCAll` is the union of the seven groups. Use the seven individual
> > outputs for the provided export script. Adding `MCAll` would count
> > the same simulation twice.
> {: .solution}
{: .challenge}

{% include links.md %}
