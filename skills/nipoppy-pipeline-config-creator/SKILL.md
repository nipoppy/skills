---
name: nipoppy-pipeline-config-creator
description: Creates the configuration files that let Nipoppy run a neuroimaging command-line tool. Use when a user wants to add a tool or pipeline to Nipoppy, or adapt an existing Nipoppy pipeline to a newer version of its tool.
license: MIT
---

# Nipoppy pipeline config creator

## Important rules

- Run `nipoppy <command> -h` before using a command for the first time.
  Use only the flags it shows.
- Read Nipoppy docs pages for the installed version (`nipoppy --version`) at `https://raw.githubusercontent.com/nipoppy/nipoppy/<VERSION>/docs/source/<PAGE>`.
  Tags have no `v` prefix.
  If a page is missing at that tag, list the tag's files (`https://api.github.com/repos/nipoppy/nipoppy/git/trees/<VERSION>?recursive=1`) and find the page that covers the same topic.
  If no page does, use `main` and say so in the report.
- Do not edit descriptors.
  If one is missing or fails `bosh validate`, write or fix the descriptor first, from the tool's command-line help.
  If one looks wrong in another way, report it.
- Ask the user instead of guessing.
  If no user is available, choose, and list the choice as an assumption.
- Do not install, run or upload the bundle unless the user asks.

## Bundle files

| File           | Content                                                                                                        |
| -------------- | -------------------------------------------------------------------------------------------------------------- |
| `config.json`  | Name, version and container of the pipeline, its `STEPS` (each step names its other files) and its `VARIABLES` |
| descriptor     | Boutiques descriptor of the tool's command line                                                                |
| invocation     | Argument values, keyed by descriptor input `id`                                                                |
| tracker config | Processing only: output paths that exist only after a successful run                                           |
| HPC config     | Scheduler resources for HPC jobs                                                                               |
| `README.md`    | Optional notes about the pipeline, such as usage and a changelog                                               |
| `zenodo.json`  | Metadata for publishing on Zenodo                                                                              |

## Step 1: Gather inputs

1. Get a Boutiques descriptor for the target tool version, and check it with `bosh validate <DESCRIPTOR>`.
2. Look for an existing bundle of the same tool: a path the user gives, a sibling `<name>-<version>/` directory, or `nipoppy pipeline search <name>`.  
   To use one from Zenodo, read its files at `https://zenodo.org/api/records/<ID>/files/<FILE>/content`.
3. If a bundle for the target version already exists, locally or on Zenodo, tell the user where it is (path or Zenodo ID).
   Stop unless they want a new one.

## Step 2: Scaffold

1. Pick the pipeline type.
   With a reference bundle, use its `PIPELINE_TYPE`.
   Otherwise, infer it from the descriptor and the tool's docs:

   | Type | The tool... |
   |---|---|
   | `bidsification` | converts DICOM or other non-BIDS data to BIDS |
   | `processing` | runs on BIDS data and writes derivatives |
   | `extraction` | turns processing outputs into tabular measures (IDPs) |

2. Create the bundle files:

   ```bash
   nipoppy pipeline create --type <TYPE> --source-descriptor <DESCRIPTOR> <name>-<version>
   ```

   A reference bundle needs a new descriptor for each distinct `DESCRIPTOR_FILE` in its `STEPS`.
   If the pipeline has several descriptors, one per step, run the command once per descriptor in scratch space.
   Then merge the results into one bundle, with one `config.json` that lists every step.
3. Check that `NAME`, `VERSION` and `CONTAINER_INFO.URI` in `config.json` match the descriptor's `name`, `tool-version` and `container-image`.
   If the descriptor has no container image, ask for one.

## Step 3: Fill in the files

This step is most of the work.
Follow the instructions for your case.
Do not write a `README.md` unless the user asks for one.

| Case | Instructions |
|---|---|
| Step 1 found a bundle for another version of the tool. It is the reference bundle. | [references/from-existing-version.md](references/from-existing-version.md) |
| Step 1 found no bundle for another version. | [references/new-pipeline.md](references/new-pipeline.md) |

## Step 4: Validate

1. Run `nipoppy pipeline validate <BUNDLE_DIR>` and fix every error.
2. Search the bundle for template values that `nipoppy pipeline create` wrote and you didn't replace, such as `str_<id>_..`, `example_<id>`, `/path/to/<id>` or `_example.txt`.
3. If `nipoppy-pipeline-tools` is on PATH, run `nipoppy-pipeline-tools check <BUNDLE_DIR>`.
4. Offer a test run: install the bundle in a test study and run it on one participant-session of a local or public dataset.  
   Only this shows that the command works in the container and that the tracker paths appear.  
   Do it only if the user agrees, since it may pull and image or take a long time.

## Step 5: Report

Give the user a report in this form.
Leave out a section that would be empty.
With a reference bundle, "Changes" lists how the new bundle differs from it, and "Fixes to the reference" lists its mistakes that you corrected.
Without one, "Changes" lists the values you filled in, and there is no "Fixes to the reference" section.

```markdown
## <name> <version>: <path to the bundle>

Built from <the reference bundle, or "scratch">.

### Changes
| File | Change | Source |
|---|---|---|
| invocation | `session_id` is now a list | descriptor: `list` became true |
| tracker | added `QC/[[NIPOPPY_BIDS_PARTICIPANT_ID]].html` | tool docs: <URL> |
| config.json | `ANALYSIS_LEVEL` is `participant` | my choice: the tool has no session input |

### Fixes to the reference
- <only with a reference bundle: a value that was wrong in it, what it is now, and how you know>

### To check
- <anything unconfirmed, e.g. a tracker path not seen in a real run>
- <setup the tool needs outside Nipoppy, e.g. a one-time download>

### Validation
- `nipoppy pipeline validate`: <passed, or the remaining errors>
- test run: <result, or "not run">
```
