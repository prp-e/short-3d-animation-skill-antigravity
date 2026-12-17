# From a reference to a performance

Use this route only for selected reconstruction assets. For character bases and direct modeling follow the [character studio](character-studio.md).

## Plan the assets before generating images

List each selected asset alongside its PNG, TripoSR output, Blender object, control and proof frame. For example, a tabby needs a fitted spine and eyes, a box needs a hinged lid and a meter needs a moving pointer. The camera plan tells you which sides must withstand close inspection. Keep this list in the production workspace.

Generate one high-resolution transparent PNG per distinct subject. Include the whole silhouette and a margin. Use soft even light, a relaxed pose, separated limbs and an angle that shows the important surfaces. Avoid cast shadows on an invisible floor, cropped feet, text and overlapping objects. Give a person, seat and control separate images even when they will touch. Generate an environment design for spatial continuity when helpful. Build its foreground, furniture and contact surfaces in 3D.

Use the original reference as the anchor for new views. Preserve facial proportions, clothing, anatomy, assistive devices, materials and scale. On revisions reuse the approved PNG and corresponding reconstruction unless the design changes. Additional views guide repairs and texturing. Keep one consistent mesh and rig across cuts.

## Generate a 3D character render

Inspect any supplied images first. Attach the approved identity reference to the image editor and generate a clean render of that same person. Preserve distinctive features, age, body proportions, anatomy, clothing and accessibility details. With no source, establish one approved design and use it for all subsequent views.

Adapt this prompt to the subject and planned motion.

> Render a single original character as a polished, semi-realistic digital 3D model in a studio viewport. Show the complete figure in a natural neutral pose suitable for rigging. Keep visible joints readable and leave space between independently moving parts. Use a near-frontal camera with mild perspective, sculpted facial planes, clear hair masses, subtle material differences, soft broad light and gentle fill. Keep the silhouette crisp on transparent alpha. Exclude the studio floor, interface, dramatic shadows, depth blur and motion blur.

Inspect the result at face and silhouette scale. Regenerate fused or cropped shapes before inference. For difficult profiles and hidden surfaces, generate aligned side and rear views separately. Feed one clean hero view to TripoSR. Use the other views as Blender modeling guides. Reserve the scene lighting for the set.

## Reconstruct, fit and preserve

Run [mesh.py](../scripts/mesh.py) in a new destination for each PNG. Keep the GLB or PLY and adjacent JSON together. The sidecar records the image and mesh hashes. For older pairs without a sidecar, check the original inference log and inspect the match. Do not treat a filename as proof of origin.

Import [reconstruction.py](../scripts/reconstruction.py) from a project script with the skill's scripts directory on the Python path. Call `import_subject(label, png, mesh)` for each pair in the same scene. It checks an available sidecar, preserves materials or maps vertex colors, packs the reference and returns the imported mesh objects. It keeps existing objects in the scene. The helper does not fit, project textures or choose a rig automatically.

## Build new animation geometry in Blender

1. Preserve the untouched import. Align its scale, axes, floor and landmarks with the image guides using a parent transform. Inspect profile, front and three-quarter views. Mark likely single-view errors such as fused fingers or a flattened back.
2. Start a fresh mesh over the TripoSR form. Place new vertices with face snapping or Shrinkwrap and build connected quad strips following the silhouette and major volumes. Correct occluded areas using the other views. Keep separate surfaces apart near lips, fingers and clothing. Apply the projection before posing and inspect the result from every planned camera. Duplicating, smoothing or decimating the scan alone leaves the original deformation problems.
3. Build closed loops around eyes and mouth, route shoulders into the torso and add support loops on both sides of bending joints. Model eyelids and mouth interiors where the shots need them. Give hair, garments and moving hardware appropriate clearance. For rigid props rebuild the shell around the measured profile, separate moving components at real seams and model their hidden contact faces.
4. Unwrap the new model. Transfer colors and fine surface detail from the source with a selected-to-active bake or reproject the approved images onto the supported regions. Paint missing areas, remove baked shadows and check seams under neutral and moving light. Compare the rebuilt silhouette and facial landmarks against the source before binding.
5. Call `register_rebuild(source, model)` from the reconstruction helper for each finished surface and its imported source part. This records the link and hides the source. It does not create topology. Keep sources in the editable scene, exclude them from custom renderers and bind only the new surfaces. Reuse an approved rebuild and rig across cuts and revisions.
6. Test extreme poses, blink, jaw opening, silhouette turns and prop contact. Repair pinching, sliding textures and intersections before final keyframes. Return to the image or inference stage if important volumes are missing. Disclose blockers and obtain agreement before substituting a featured asset.

## Check the saved production

Pack dependencies, save, reopen in a fresh process and call `check_rebuilds(bpy.context.scene, {"Cat", "Box", "Meter"})` with the actual subject labels. This verifies packed image bytes, separate mesh data and links to hidden sources. It cannot confirm visible use, correct weights or good animation.

Check a rendered frame for each featured asset against the asset list. Confirm the final camera sees the rebuilt geometry, including the moving part. Compare evaluated vertices in local space for skin deformation, and check world-space contact for planted feet, switches and hinges. Compare nearby frames before and after the event. For custom rendering, sample evaluated geometry every animated frame and compare its materials and timing with the editable scene.
