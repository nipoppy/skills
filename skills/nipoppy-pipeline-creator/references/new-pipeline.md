# Step 3 without a reference bundle

Fill in the files that Step 2 of SKILL.md created, using the descriptor and the tool's docs.

## Step 3.1: Look for examples

Before filling in the files, look at how others have configured similar tools.
Use what you find for structure and patterns, not for values specific to this tool.

1. Search Zenodo for Nipoppy bundles of the same pipeline type with `nipoppy pipeline search <keyword> --type <TYPE>`.
   Read a record's files at `https://zenodo.org/api/records/<ID>/files/<FILE>/content`.
2. Read the tool's example commands in its docs, README or container instructions, to see which optional inputs people usually set.
3. Look for published outputs of the tool, such as derivatives datasets on OpenNeuro, to see its output file tree.

List what you used as sources in the report.

## Step 3.2: Edit `config.json`

The Nipoppy docs page `how_to_guides/pipeline_create/index.md` describes each field.

- Set `ANALYSIS_LEVEL` to the smallest unit that one run of the tool can be limited to.
  Nipoppy runs the tool once per unit.

  | `ANALYSIS_LEVEL` | One run per... | Use when the tool accepts... |
  |---|---|---|
  | `participant_session` (default) | participant-session | a participant and a session filter |
  | `participant` | participant, covering all its sessions | a participant filter only |
  | `session` | session, covering all participants | a session filter only |
  | `group` | study | neither, or the tool analyses the whole group |

- Set `GENERATE_PYBIDS_DATABASE` to `true` if the tool accepts a PyBIDS database path, and to `false` otherwise.
- For an input value that has no default and differs per study, such as a license file or a task label, add a `VARIABLES` entry (name and description).
- Add `CONTAINER_CONFIG` entries only if the tool itself needs them.
- HPC config: set the resources the tool's docs recommend.
  If they give none, make a best guess from the tool's docs and similar tools, and report it as a guess.

## Step 3.3: Edit the invocation

1. Give a value to every input that the descriptor or the tool's docs say is required.
   - Never hardcode study paths or participant/session IDs.
     Use the substitutions (`[[...]]` placeholders) that the Nipoppy docs page `reference/substitutions.md` lists for invocation files of this pipeline type.
   - Refer to a `VARIABLES` entry by its name in double brackets, e.g. `"fs_license_file": "[[FREESURFER_LICENSE_FILE]]"`.
2. Set the tool's participant, session and work-directory inputs, if it has them, so that one run covers one unit of `ANALYSIS_LEVEL`.
   For example, MRIQC at `participant_session`:

   ```json
   "participant_label": ["[[NIPOPPY_PARTICIPANT_ID]]"],
   "session_id": ["[[NIPOPPY_SESSION_ID]]"],
   "work_dir": "[[NIPOPPY_DPATH_PIPELINE_WORK]]"
   ```

3. For other optional inputs, check the tool's docs for commonly used settings, such as output spaces or resource limits.
   Suggest them to the user, and add only those they accept.

## Step 3.4: Edit the tracker (processing pipeline only)

1. Set `PATHS` to the outputs that exist only after a successful run.
   Take them from the tool's docs.
   Write them as patterns, with the substitutions listed for tracker files in place of IDs.
2. If the docs are unclear, take the patterns from the output tree of the test run in Step 4 of SKILL.md.
3. Set `PARTICIPANT_SESSION_DIR` to the output directory of one participant-session.
   If outputs have no session level, use the participant directory.
