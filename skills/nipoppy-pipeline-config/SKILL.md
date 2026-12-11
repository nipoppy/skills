---
name: nipoppy-pipeline-config
description: Creates Nipoppy pipeline config bundles (config.json plus descriptor, invocation, tracker and HPC files) for a bidsification, processing or extraction tool, either from scratch or by updating the bundle of another version of the same tool. Use when a user wants to add a tool to Nipoppy, write or scaffold a pipeline config or bundle, or update a pipeline config to a new tool version.
license: MIT
---

# Nipoppy pipeline config

## Important rules

- Run `nipoppy <command> -h` before using a command for the first time. Use only the flags it shows.
- Read Nipoppy's docs for the installed version (`nipoppy --version`). They are at `https://raw.githubusercontent.com/nipoppy/nipoppy/<VERSION>/docs/source/<PATH>`. Tags have no `v` prefix; if a file is missing at that tag, use `main`.
  - Substitutions (`[[...]]` placeholders) are in `reference/substitutions.md`. Each file type may use only the substitutions listed for it.
  - Field details are in `how_to_guides/pipeline_create/index.md`.
- Never hardcode study paths or participant/session IDs. Use substitutions instead. For a value that has no default and differs per study (a license file, a task label), add a `VARIABLES` entry to `config.json` and use it as `[[NAME]]`.
- Nipoppy binds only the study root into the container. For each path variable that can point outside the study, add `"--bind", "[[NAME]]"` to `CONTAINER_CONFIG.ARGS`.
- Do not edit descriptors.
  - If one is missing or fails `bosh validate`, use the `boutiques-descriptor-creator` skill first.
  - If one looks wrong in other ways (e.g. a command the image may not have), report it.
- Ask the user instead of guessing when the pipeline type is unclear, a value has no obvious source, or you cannot tell which outputs mark a finished run. If no user is available, choose, and list the choice as an assumption.
- Do not install, run or upload the bundle unless asked. For installing and running, use the `nipoppy-cli` skill.

## Bundle files

| File | Content |
|---|---|
| `config.json` | `NAME`, `VERSION`, container, `STEPS` (each step names its other files), `VARIABLES`; `PROC_DEPENDENCIES` for extraction |
| descriptor | Boutiques descriptor of the tool |
| invocation | Argument values, keyed by descriptor input `id` |
| tracker | Processing only: output `PATHS` that exist only after a successful run |
| HPC config | Scheduler resources. Keep the template defaults unless the user gives values. |
| `README.md` | Optional, written by people. Do not create one. |
| `zenodo.json` | Only for publishing. Leave it alone. |

## Step 1: Gather inputs

1. Get a Boutiques descriptor for the target tool version, and check it with `bosh validate <DESCRIPTOR>`.
2. Look for an existing bundle of the same tool. Check, in order:
   - a path the user gives
   - sibling `<name>-<version>/` directories
   - `nipoppy pipeline search <name>`
3. If a bundle for the target version already exists, tell the user and stop, unless they want a new one.
4. Pick the instructions for your case. A bundle of another version is the reference. To use one from Zenodo, ask the user for a local copy.

| Reference bundle | Instructions |
|---|---|
| Found | [references/from-existing-version.md](references/from-existing-version.md) |
| None | [references/new-pipeline.md](references/new-pipeline.md) |

## Step 2: Validate

1. Run `nipoppy pipeline validate <BUNDLE_DIR>` and fix every error.
   - If there is a reference bundle, validate it too.
   - Errors the reference also has come from the installed Nipoppy version. Report them; don't fix them.
2. Search the bundle for template values that `nipoppy pipeline create` wrote and you didn't replace, such as `str_<id>_..`, `example_<id>`, `/path/to/<id>` or `_example.txt`.
3. If `nipoppy-pipeline-tools` is on PATH, run `nipoppy-pipeline-tools check <BUNDLE_DIR>`.

## Step 3: Report

Give the user:
- the bundle path and the files written
- the change list from your case's instructions
- assumptions, each with its source (descriptor, tool docs, or your own choice)
- validation results
- what to check by hand, e.g. HPC resources, or whether the tracked paths really appear in a test run
