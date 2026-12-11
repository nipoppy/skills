# New version from a reference bundle

Change the reference only where the tool changed.
Keep everything else identical, including step names, file names, comments, variables and HPC settings.

The reference can be wrong.
Only a real run shows whether its command works and its tracker paths appear (Step 3 of SKILL.md).
If something in it looks wrong, keep it and report it, so that the new bundle differs from the reference only where the tool changed.

## Step 1: Copy the reference

1. Get a new descriptor for each distinct `DESCRIPTOR_FILE` in the reference `STEPS`.
2. Copy the reference bundle to `<name>-<new_version>/` next to it.
   Replace each descriptor with the new one, keeping the reference's file names.
3. Set `VERSION` in `config.json`.
   Then search the bundle for the old version.
   - Update text that names the tool's version, such as a README title.
   - Leave history alone, such as a README changelog.
     Tell the user it needs a new entry.

## Step 2: Find what changed

1. Compare each pair of descriptors.
   Run this from the skill's directory, with any Python 3.9+:

   ```bash
   python3 scripts/diff_descriptors.py <OLD_DESCRIPTOR> <NEW_DESCRIPTOR>
   ```

   It lists added (`+`), removed (`-`) and changed (`~`) inputs and output files by `id`, ignoring descriptions.
2. Processing only: find out whether the tracked output paths changed.
   Check the tool's docs and release notes first.
   Notes that don't mention output paths leave them unconfirmed, not unchanged.
3. If they don't settle it, ask the user before cloning the tool's repo into scratch space.
   Then read `git diff <OLD_TAG> <NEW_TAG>` for the code that names those outputs.
4. If a dependency names an output, compare that dependency's pinned versions too.
   Stop once each tracked path is confirmed or can't be checked further.
   List unconfirmed paths in the report.

## Step 3: Apply the changes

- **Invocation:** change only keys the diff touches.
  - **Removed input with a value:** if the tool's help shows it was renamed, move the value to the new key.
    Otherwise, delete it and report it.
  - **`list` changed:** wrap the value in a list, or unwrap it.
  - **`value-choices` changed:** make sure the value is still allowed.
  - **New required input:** give it a value, as in Step 4 of [new-pipeline.md](new-pipeline.md).
- **Tracker:**
  - Change a path only if its output was renamed or moved, and remove it if the output is no longer produced.
  - Keep the path when the evidence is unclear.
  - Do not add paths.
- **`config.json`:** add a `VARIABLES` entry only when a new input needs one.
  Remove one only when the invocation no longer uses it.
- **Other files:** do not change them.
