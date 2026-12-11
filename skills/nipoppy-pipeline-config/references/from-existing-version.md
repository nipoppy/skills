# New version from a reference bundle

Change the reference only where the tool changed. Everything else stays identical: step names, file names, comments, variables and HPC settings.

## Step 1: Copy the reference

1. You need a new descriptor for each distinct `DESCRIPTOR_FILE` in the reference `STEPS`.
2. Copy the reference bundle to `<name>-<new_version>/` next to it.
3. Replace each descriptor with the new one. Keep the reference's file names.
4. Set `VERSION` in `config.json`.
5. Search the bundle for other occurrences of the old version.
   - Update those that name the tool's version, such as a README title.
   - Leave history alone, such as a README changelog. Tell the user it needs a new entry.

## Step 2: Find what changed

1. Compare each pair of descriptors. Run this from the skill's directory, with any Python 3.9+:

   ```bash
   python3 scripts/diff_descriptors.py <REFERENCE_DESCRIPTOR> <NEW_DESCRIPTOR>
   ```

   It lists added (`+`), removed (`-`) and changed (`~`) inputs and output files, ignoring descriptions.
2. Processing only: find out whether the tracked output paths changed.
   1. Read the tool's release notes between the two versions.
   2. If you have a git checkout of the tool, read `git diff <OLD_TAG> <NEW_TAG>` only for the code that names those outputs.
   3. Stop once each tracked path is confirmed, or once its naming is decided outside the repo, e.g. in a dependency. List any unconfirmed paths in the report.

## Step 3: Apply the changes

- **Invocation:** change only keys the diff touches.
  - **Removed input:** delete its key. If a similar input was added, check the tool's help or changelog. If it was renamed, move the value to the new key.
  - **`list` now `true`:** wrap the value in a list. **`list` now false:** unwrap it.
  - **`value-choices` changed:** make sure the value is still allowed.
  - **Type changed between `String` and `File`:** no change is needed.
  - **New required input:** give it a value, as in Step 4 of [new-pipeline.md](new-pipeline.md).
- **Tracker:**
  - Change a path only if its output was renamed or moved. Remove it if the output is no longer produced.
  - If the evidence is unclear, keep the path.
  - Do not add paths.
- **`config.json`:**
  - Add a `VARIABLES` entry only when a new input needs one.
  - Remove a variable only when the invocation no longer uses it.
- **Other files:** do not change them.

## Change list for the report

- each invocation change, and the descriptor change behind it
- removed inputs that had values, so the user can decide whether something replaces them
- tracker path changes, the sources you checked, and any unconfirmed paths
