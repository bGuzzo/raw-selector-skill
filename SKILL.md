---
name: raw-selector
description: 
   Organize Sony a7 II ARW photos using existing previews. 
   Use for burst culling, focus and pose review, panorama preservation, 
   and moving RAW files into selected or discarded folders.
---

# RAW Selector

Sort every `.ARW` file in one folder into `selected/` and `discarded/` using its existing previews. 
Never edit, overwrite, or delete a RAW or preview. 
Do not run the preview generator.

1. Stop unless the folder has `.ARW` files and the existing `preview/` folder holds a nonempty `<original>.jpg` for each one. 
   Stop if `selected/` or `discarded/` already exists. 
   Report missing previews.

2. Inspect every preview in filename order. 
   Filenames preserve capture order. 
   Do not open the full RAWs.

3. Decide:
   - Panorama sweeps first. Keep every frame of each sweep. 
   Among clearly duplicate attempts for one scene, keep the best complete sweep.
   
   - Discard clear misses: defocus, motion blur, accidental frames, and clearly wrong model poses. 
   Use expression only to break ties.
   
   - Otherwise keep one best frame per scene or burst. 
   A genuine new camera angle is a separate capture: keep its best frame too for user review. 
   Near-identical burst frames never count as new angles.
   
   - If tied or unsure, put the best candidate in `selected/` and flag it. 
   Never discard on doubt.

4. Create `selected/` and `discarded/` inside the input folder. 
   Move each original RAW into exactly one of them. 
   Move nothing else. Never overwrite. 
   On a failed move, stop and report.

5. Verify every source RAW is in exactly one folder. 
   Keep `preview/` and every preview untouched.

6. Report counts and the selected filenames, grouped by scene. 
   Mark panoramas and review picks with a short reason. 
   Do not post-process or commit.
