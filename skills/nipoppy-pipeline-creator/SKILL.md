---
name: nipoppy-pipeline-creator
description: Creates the configuration files that let Nipoppy run a neuroimaging command-line tool. Use when a user wants to add a tool or pipeline to Nipoppy, or adapt an existing Nipoppy pipeline to a newer version of its tool.
license: MIT
---

# Nipoppy pipeline creator

## Important rules

- Run `nipoppy <command> -h` before using a command for the first time.
  Use only the flags it shows.
- Read Nipoppy docs pages for the installed version (`nipoppy --version`) at `https://raw.githubusercontent.com/nipoppy/nipoppy/<VERSION>/docs/source/<PAGE>`.
  Tags have no `v` prefix.
  If a page is missing at that tag, list the tag's files (`https://api.github.com/repos/nipoppy/nipoppy/git/trees/<VERSION>?recursive=1`) and find the page that covers the same topic.
  If no page does, use `main` and say so in the report.
- Do not edit descriptors.
  If one is missing or fails `bosh validate`, use the `boutiques-descriptor-creator` skill first.
  If one looks wrong in another way, report it.
- Ask the user instead of guessing.
  If no user is available, choose, and list the choice as an assumption.
- Do not install, run or upload the bundle unless the user asks.
  For installing and running, use the `nipoppy-cli` skill.

## Bundle files

| File | Content |
|---|---|
| `config.json` | Name, version and container of the pipeline, its `STEPS` (each step names its other files) and its `VARIABLES` |
| descriptor | Boutiques descriptor of the tool's command line |
| invocation | Argument values, keyed by descriptor input `id` |
| tracker | Processing only: output paths that exist only after a successful run |
| HPC config | Scheduler resources for HPC jobs |
| `README.md` | Optional notes written by people |
| `zenodo.json` | Metadata for publishing on Zenodo |

## Step 1: Gather inputs

1. Get a Boutiques descriptor for the target tool version, and check it with `bosh validate <DESCRIPTOR>`.
2. Look for an existing bundle of the same tool: a path the user gives, a sibling `<name>-<version>/` directory, or `nipoppy pipeline search <name>`.
   To use one from Zenodo, ask the user for a local copy.
3. If a bundle for the target version already exists, locally or on Zenodo, tell the user where it is (path or Zenodo ID).
   Stop unless they want a new one.

## Step 2: Build the bundle

This step is most of the work.
Follow the instructions for your case.

| Case | Instructions |
|---|---|
| Step 1 found a bundle for another version of the tool. It is the reference bundle. | [references/from-existing-version.md](references/from-existing-version.md) |
| Step 1 found no bundle for another version. | [references/new-pipeline.md](references/new-pipeline.md) |

## Step 3: Validate

1. Run `nipoppy pipeline validate <BUNDLE_DIR>` and fix every error.
   - If there is a reference bundle, validate it too.
   - Errors the reference also has come from the installed Nipoppy version.
     Report them instead of fixing them.
2. Search the bundle for template values that `nipoppy pipeline create` wrote and you didn't replace, such as `str_<id>_..`, `example_<id>`, `/path/to/<id>` or `_example.txt`.
3. If `nipoppy-pipeline-tools` is on PATH, run `nipoppy-pipeline-tools check <BUNDLE_DIR>`.
4. Offer a test run: install the bundle in a test study and run it on one participant-session of a local or public dataset, with the `nipoppy-cli` skill.
   Only this shows that the command works in the container and that the tracker paths appear.
   Do it only if the user agrees, since it pulls the image.

## Step 4: Report

Give the user a report in this form.
Leave out a section that would be empty.

```markdown
## <name> <version>: <path to the bundle>

Built from <the reference bundle, or "scratch">.

### Changes
| File | Change | Source |
|---|---|---|
| invocation | `session_id` is now a list | descriptor: `list` became true |
| tracker | added `QC/[[NIPOPPY_BIDS_PARTICIPANT_ID]].html` | tool docs: <URL> |
| config.json | `ANALYSIS_LEVEL` is `participant` | my choice: the tool has no session input |

### To check
- <anything unconfirmed, e.g. a tracker path not seen in a real run>
- <setup the tool needs outside Nipoppy, e.g. a one-time download>

### Validation
- `nipoppy pipeline validate`: <passed, or the errors and whether the reference has them too>
- test run: <result, or "not run">
```
