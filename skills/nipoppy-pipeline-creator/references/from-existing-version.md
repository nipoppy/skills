# Step 3 with a reference bundle

Fill in the files that Step 2 of SKILL.md created with the reference's values, then apply what changed in the tool.

The reference is a source of values, not ground truth.
It can be wrong.

- If a reference value is wrong in a way you can check without running the tool, fix it.
  Examples: a validation error, a leftover template value, a substitution not allowed in that file, or a value that the new descriptor or the tool's docs contradict.
  List it under "Fixes to the reference" in the report.
- If only a run could tell, keep the reference's value and list it under "To check".

## Step 3.1: Carry over reference values

1. In `config.json`, keep `NAME`, `VERSION`, `PIPELINE_TYPE`, `SCHEMA_VERSION` and `CONTAINER_INFO` as `nipoppy pipeline create` wrote them.
   Take everything else from the reference, including its comments.
   This covers each step's name, fields and file names, plus `CONTAINER_CONFIG` and `VARIABLES`.
2. Rename the created step files to the reference's file names.
   Replace the content of the invocation and tracker with the reference's.
3. Copy the reference's other files, such as the HPC config and the PyBIDS ignore file, but not `README.md`.
   If the reference has a README, ask the user whether they want a similar one for the new version.

## Step 3.2: Find what changed

1. Compare each pair of descriptors:

   ```bash
   diff -u <(python3 -m json.tool --sort-keys <OLD_DESCRIPTOR>) <(python3 -m json.tool --sort-keys <NEW_DESCRIPTOR>)
   ```

   Use the `"id"` lines in the context to tell which input each change belongs to.
   Ignore changes that only touch descriptions.
2. Processing only: find out whether the tracked output paths changed.
   Check the tool's docs and release notes first.
   Notes that don't mention output paths leave them unconfirmed, not unchanged.
3. If they don't settle it, ask the user before cloning the tool's repo into scratch space.
   Then read `git diff <OLD_TAG> <NEW_TAG>` for the code that names those outputs.
4. If a dependency names an output, compare that dependency's pinned versions too.
   Stop once each tracked path is confirmed or can't be checked further.
   List unconfirmed paths in the report.

## Step 3.3: Apply the changes

- **Invocation:** change only keys the diff touches.
  - **Removed input with a value:** if the tool's help shows it was renamed, move the value to the new key.
    Otherwise, delete it and report it.
  - **`list` changed:** wrap the value in a list, or unwrap it.
  - **`value-choices` changed:** make sure the value is still allowed.
  - **New required input:** give it a value, as in Step 3.2 of [new-pipeline.md](new-pipeline.md).
- **Tracker:**
  - Change a path only if its output was renamed or moved, and remove it if the output is no longer produced.
  - Keep the path when the evidence is unclear.
  - Do not add paths.
- **`config.json`:** add a `VARIABLES` entry only when a new input needs one.
  Remove one only when the invocation no longer uses it.
- **Other files:** do not change them.
