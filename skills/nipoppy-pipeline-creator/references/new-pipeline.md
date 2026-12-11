# New pipeline (no reference bundle)

## Step 1: Pick the pipeline type

| Type | The tool... |
|---|---|
| `bidsification` | converts DICOM or other non-BIDS data to BIDS |
| `processing` | runs on BIDS data and writes derivatives |
| `extraction` | turns processing outputs into tabular measures (IDPs) |

Infer the type from the descriptor and the tool's docs.

## Step 2: Scaffold

```bash
nipoppy pipeline create --type <TYPE> --source-descriptor <DESCRIPTOR> <name>-<version>
```

## Step 3: Edit `config.json`

- Check that `NAME`, `VERSION` and `CONTAINER_INFO.URI` match the descriptor's `name`, `tool-version` and `container-image`. If the descriptor has no container image, ask for one.
- Set `ANALYSIS_LEVEL` to `participant` or `group` if the tool itself loops over sessions or participants.
- Set `GENERATE_PYBIDS_DATABASE` to `true` only if the tool accepts a PyBIDS database path.
- Add `CONTAINER_CONFIG` entries only if the tool itself needs them.
- HPC config: use the resources the tool's docs recommend. If they give none, keep the defaults and report that they are unchecked.

## Step 4: Edit the invocation

1. Give a value to every input that the descriptor or the tool's docs say is required. Use substitutions for paths and IDs, in the ID form (with or without the `sub-`/`ses-` prefix) that the tool expects.
2. Set the tool's participant, session and work-directory inputs, if it has them, so that one run covers one unit of `ANALYSIS_LEVEL`.
3. Leave out any other optional input unless the user asks for it.

## Step 5: Edit the tracker (processing only)

1. Set `PATHS` to the outputs that exist only after a successful run, as patterns with ID substitutions. Take them from the tool's docs.
2. If the docs are unclear, ask the user for permission to run the pipeline once on one participant-session of a local or public dataset, with the `nipoppy-cli` skill. Then derive the patterns from the output tree.
3. Set `PARTICIPANT_SESSION_DIR` to the output directory of one participant-session. If outputs have no session level, use the participant directory.
