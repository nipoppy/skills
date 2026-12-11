---
name: nipoppy-pipeline-creator
description: Creates the configuration files that let Nipoppy run a neuroimaging tool, either from scratch or by adapting the files of another version of the same tool. Use when a user wants to add a tool or pipeline to Nipoppy, or move an existing Nipoppy pipeline to a newer version of its tool.
license: MIT
---

# Nipoppy pipeline creator

## Important rules

- Run `nipoppy <command> -h` before using a command for the first time. Use only the flags it shows.
- Read Nipoppy's docs for the installed version (`nipoppy --version`) at `https://raw.githubusercontent.com/nipoppy/nipoppy/<VERSION>/docs/source/<PATH>`. Tags have no `v` prefix. If a file is missing at that tag, list the tag's files (`https://api.github.com/repos/nipoppy/nipoppy/git/trees/<VERSION>?recursive=1`) and find the page that covers the same topic. If no page does, use `main` and say so in the report.
  - Substitutions (`[[...]]` placeholders) are in `reference/substitutions.md`. Each file type may use only the substitutions listed for it.
  - Field details are in `how_to_guides/pipeline_create/index.md`.
- Never hardcode study paths or participant/session IDs. Use substitutions instead. For a value that has no default and differs per study, such as a license file or a task label, add a `VARIABLES` entry to `config.json` and use it as `[[NAME]]`.
- Do not edit descriptors. If one is missing or fails `bosh validate`, use the `boutiques-descriptor-creator` skill first. If one looks wrong in another way, report it.
- Nipoppy runs containers through Boutiques, which ignores the image's entrypoint. The first word of the descriptor's `command-line` must be a program inside the image. Check this against the tool's docs or Dockerfile, and report a mismatch as a descriptor problem.
- Ask the user instead of guessing. If no user is available, choose, and list the choice as an assumption.
- Do not install, run or upload the bundle unless the user asks. For installing and running, use the `nipoppy-cli` skill.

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
2. Look for an existing bundle of the same tool: a path the user gives, a sibling `<name>-<version>/` directory, or `nipoppy pipeline search <name>`. To use one from Zenodo, ask the user for a local copy.
3. If a bundle for the target version already exists, locally or on Zenodo, tell the user where it is (path or Zenodo ID). Stop unless they want a new one.

## Step 2: Build the bundle

This step is most of the work. Follow the instructions for your case. A bundle of another version of the tool is the reference.

| Reference bundle | Instructions |
|---|---|
| Found | [references/from-existing-version.md](references/from-existing-version.md) |
| None | [references/new-pipeline.md](references/new-pipeline.md) |

## Step 3: Validate

1. Run `nipoppy pipeline validate <BUNDLE_DIR>` and fix every error.
   - If there is a reference bundle, validate it too.
   - Errors the reference also has come from the installed Nipoppy version. Report them instead of fixing them.
2. Search the bundle for template values that `nipoppy pipeline create` wrote and you didn't replace, such as `str_<id>_..`, `example_<id>`, `/path/to/<id>` or `_example.txt`.
3. If `nipoppy-pipeline-tools` is on PATH, run `nipoppy-pipeline-tools check <BUNDLE_DIR>`.

## Step 4: Report

Give the user:
- the bundle path
- each change you made and its source (descriptor, tool docs, or your own choice)
- anything unconfirmed
- setup the tool needs outside Nipoppy, such as a one-time download
- the validation results
