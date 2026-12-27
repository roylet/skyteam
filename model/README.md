# Editable model

`project/` is a copy of the model in the 3D Builds artifact on claude.ai. To restore it, give these files to Claude and ask for a 3D Builds artifact made from them.

- `main.asm.txt` is the whole console. Set `packed` to 1 to see it packed under the original lid.
- `*.part.txt` and the other `*.asm.txt` files are written by `generate.py`. Change the script, not these files, or the next run will overwrite your edits.
- `try_it.tab.txt` (the interactive scenes) and `design.json` are edited by hand.

The artifact's cached previews (`*.mesh.txt`) are left out, because the page can rebuild them.

This is a copy, so changes made in the artifact don't appear here by themselves.
