# New pipeline (no reference bundle)

## Step 1: Pick the pipeline type

| Type | The tool... |
|---|---|
| `bidsification` | converts DICOM or other non-BIDS data to BIDS |
| `processing` | runs on BIDS data and writes derivatives |
| `extraction` | turns a processing pipeline's outputs into tabular measures (IDPs) |

Infer the type from the descriptor's `name`, `description` and `command-line`, and from the tool's docs.

## Step 2: Scaffold

```bash
nipoppy pipeline create --type <TYPE> --source-descriptor <DESCRIPTOR> <name>-<version>
```

## Step 3: Edit `config.json`

- Check that `NAME`, `VERSION` and `CONTAINER_INFO.URI` match the descriptor's `name`, `tool-version` and `container-image`. If the descriptor has no container image, ask for one.
- `ANALYSIS_LEVEL`:
  - Set `participant` if the tool has no session option or handles all of a participant's sessions itself.
  - Set `group` if it handles all participants itself.
- Set `GENERATE_PYBIDS_DATABASE` to `true` only if the tool accepts a PyBIDS database path.
- Add other `CONTAINER_CONFIG` `ARGS` or `ENV_VARS` only if the tool's docs require them. Add `--nv` only when the user wants GPU runs.
- Extraction: set `PROC_DEPENDENCIES` to the processing pipeline(s) whose outputs the tool reads.

## Step 4: Edit the invocation

1. Give a value to every input that the descriptor or the tool's docs say is required. Use substitutions for paths and IDs. Pick the ID form (with or without the `sub-`/`ses-` prefix) that the tool expects.
2. If the tool has participant, session or work-directory inputs, set them, so that one run covers one participant-session.
3. Leave out any other optional input unless the user asks for it.

## Step 5: Edit the tracker (processing only)

- `PATHS`: one or two outputs that exist only after a successful run. Take them from the tool's docs.
  - Prefer the file written last, such as the final report.
  - If the docs don't give the write order, pick the main per-participant report and list it as an assumption.
- `PARTICIPANT_SESSION_DIR`: the output directory of one participant-session. The `process` tar option archives this directory. If outputs have no session level, use the participant directory.

## Change list for the report

- the pipeline type
- the variables you added
- the tracker paths and their source
