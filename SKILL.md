---
name: short-3d-animation-skill
description: Create narrated 3D shorts and Zack D Films-style explainers from topics or images. Coordinate seven Blender specialists, sculpt MPFB humans, direct Rigify performances, run five-second animation tests and stage finished films with narration and captions.
---

# Short 3D animation

Use an original, fast-paced Zack D Films-inspired visual treatment by default. Follow the user's requested look, duration, format, voice, wording and accessibility needs first. Otherwise use 30 seconds, vertical 1080 × 1920, 30 fps.

For character work follow the [character studio workflow](references/character-studio.md) from identity references through sculpting, topology, rigging, shading, acting and lighting. Use MPFB and Rigify for new humans. Run a five-second acting test before a longer character film. Preserve the same assets when revising a film. Check [tools and commands](README.md) before production. Resolve scripts from this skill directory. Work in a fresh production folder outside the installation. Use a new Blender process for scripts that reset the scene.

For character-led shorts, start with the [character performance reference](references/direction.md#character-led-stories). Use it to plan identity continuity, rigging, contact animation and lighting before generating variants. Compare the first, middle and final shots against that plan before delivery.

## Direct the action

For a supplied video, [study its motion](references/direction.md#study-motion-before-blocking) before blocking. Use the linked public example for shot rhythm and material response when appropriate.

Open mid-action on a surprising physical detail. Establish where it happens, push in to reveal the cause, then show its consequence and a reaction. Anchor each cut on a spoken verb or visual reveal. Use a cutaway or scale change when the mechanism is hidden. Keep a familiar landmark or match the direction of motion across the cut.

Write [timed speech](examples/story.json) in seconds. Generate and listen to the voice before final animation, then adjust the cue windows. If given a recording to preserve, align to its actual words and reuse it. Check specialized claims and mark fictional biography as fiction.

For each beat record the frame range, subject, action, camera path, contact or reveal frame and resulting state. Give every visible object a role and motion plan, including what drives it and when it settles. A desk can stay planted while its drawer slides, its papers shift and its shadows change. Keep intentionally fixed objects grounded.

## Optional reconstruction route for shape guides

Use this section for assets selected for reconstruction or when explicitly requested. Direct modeling and fitted character bases can proceed without inference.

Read [reconstruction and fitting](references/reconstruction.md). Generate consistent, studio-lit 3D model renders as isolated transparent PNGs for selected assets. When given images, inspect them and attach each relevant source to the image editor to render the same subject for reconstruction. Retain identity, anatomy, clothing and accessibility details. Reuse suitable existing references.

Run [TripoSR](scripts/mesh.py) for each asset or reuse its verified previous output. Import the resulting meshes into the production scene with [the reconstruction helper](scripts/reconstruction.py). Preserve the original imports as hidden shape guides. [Model each subject from scratch in Blender](references/reconstruction.md#build-new-animation-geometry-in-blender) over its TripoSR form. Build new topology for the planned motion, transfer materials, check likeness and register each rebuild. Rig and render the rebuilt surfaces. Reuse an existing verified rebuild when available.

Use procedural geometry for room structure, supporting details, internal mechanisms and local repairs. Do not silently replace a generated subject with primitives, flat image animation or a procedural lookalike. If generation or TripoSR fails, diagnose it, continue unaffected work and disclose any remaining blocker before changing the workflow.

## Rig and stage the performance

Read [production notes](references/direction.md) for staging, rigging and review. See [the reconstructed pedal example](examples/pedal.py) for a prop rig and lighting change. Design a location that belongs to the story. Block out the floor, boundaries, work surfaces and props at coherent scale. Compose foreground, action and background with real depth, parallax, contact shadows and motivated lighting.

Use recognizable proportions, expressive faces, tactile materials, strong silhouettes and a warm/cool light contrast. Keep the action readable with captions hidden. Reserve graphic overlays for information the scene cannot communicate directly. Avoid a sequence of isolated rotating models, full-screen headings or animated image cards.

Use [rigging helpers](scripts/rigging.py) or equivalent Blender controls. Weight deforming characters to anatomical skeletons. Rig rigid components around working joints and constrain moving attachments. Animate pose, eye focus, breathing, follow-through and reactions as appropriate. Show approach, contact, force transfer, release and settling in world space. Animate the mechanisms, supporting props and relevant environmental responses, even in close-ups.

Direct the acting with hand-keyed poses or cleaned performance capture. Use [active ragdoll performance](references/direction.md#active-ragdoll-performance) for secondary movement and impacts. Block the weight shift and contact poses, bake independent joint responses, correct planted contacts and check the result with a fixed camera before adding camera motion.

## Review and deliver

Map cue onsets to frame `1 + round(seconds * fps)`. Use camera markers, deliberate lens changes, tracking and focus shifts to reveal the action. Render [review frames](scripts/review.py) around each cut and contact. Check for drifting feet, hovering props, intersections, missed eyelines, abrupt scale changes and hidden causes. Preview the motion at speed with narration. Fix failures before full rendering.

Render the animated Blender scene through the final frame as numbered PNGs. Pack dependencies, reopen the saved project and run `check_rebuilds` on the subjects rebuilt from reconstruction guides when present. Verify from the rendered shots that the rebuilt subjects actually perform the planned actions. Use the finish helper with a full-length PCM WAV and a suitable bold font. Keep sound effects and music under speech. Verify the encoded runtime, final frame, intelligibility, verbatim subtitles and safe framing.

Deliver MP4 and an editable scene. Include SRT for speech. Silent acting tests need only the clip and project. Disclose missing tools, limited viewing angles, unfinished work and any differences between the project and final composite. Keep private media out of shared repositories.
