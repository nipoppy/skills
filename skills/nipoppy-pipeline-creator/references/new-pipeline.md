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

The Nipoppy docs page `how_to_guides/pipeline_create/index.md` describes each field.

- Check that `NAME`, `VERSION` and `CONTAINER_INFO.URI` match the descriptor's `name`, `tool-version` and `container-image`.
  If the descriptor has no container image, ask for one.
- Set `ANALYSIS_LEVEL` to `participant` or `group` if the tool itself loops over sessions or participants.
- Set `GENERATE_PYBIDS_DATABASE` to `true` only if the tool accepts a PyBIDS database path.
- For an input value that has no default and differs per study, such as a license file or a task label, add a `VARIABLES` entry (name and description).
- Add `CONTAINER_CONFIG` entries only if the tool itself needs them.
- HPC config: use the resources the tool's docs recommend.
  If they give none, keep the defaults and report that they are unchecked.

## Step 4: Edit the invocation

1. Give a value to every input that the descriptor or the tool's docs say is required.
   - Never hardcode study paths or participant/session IDs.
     Use the substitutions (`[[...]]` placeholders) that the Nipoppy docs page `reference/substitutions.md` lists for invocation files of this pipeline type.
   - Pick the ID form, with or without the `sub-`/`ses-` prefix, that the tool expects.
   - Use `[[NAME]]` for a `VARIABLES` entry.
2. Set the tool's participant, session and work-directory inputs, if it has them, so that one run covers one unit of `ANALYSIS_LEVEL`.
3. Leave out any other optional input unless the user asks for it.

## Step 5: Edit the tracker (processing only)

1. Set `PATHS` to the outputs that exist only after a successful run.
   Take them from the tool's docs.
   Write them as patterns, with the substitutions listed for tracker files in place of IDs.
2. If the docs are unclear, take the patterns from the output tree of the test run in Step 3 of SKILL.md.
3. Set `PARTICIPANT_SESSION_DIR` to the output directory of one participant-session.
   If outputs have no session level, use the participant directory.
