# Character studio

Use this route for character work, including character-only performance tests. Run each stage in the same project and retain one approved model per character variant. Keep the references and motion data local unless the user authorizes sharing.

## One entry point

Resolve the following sibling skills from the directory containing this skill. Read the expert guide first and load each specialist's SKILL.md at its stage. The [Scenario Labs collection](https://github.com/scenario-labs/skills/tree/main/skills/dcc/blender) supplies the seven modules. Use their local Blender Python helpers when applicable. Check the installed version and script interfaces. If a specialist is missing, use the equivalent Blender workflow below and report any limitations.

| Stage | Skill | Evidence to inspect |
| --- | --- | --- |
| Plan and review | scenario-blender-expert | Camera, scale, multi-angle proof and render budget |
| Shape | scenario-blender-sculpting | Front, profile, three-quarter silhouette and landmarks |
| Geometry | scenario-blender-retopology | Joint bends, eyelid and lip loops, normals |
| Controls | scenario-blender-rigging | Weighted stress poses and pinned contacts |
| Surface | scenario-blender-texturing-shading | Skin, iris, hair and cloth under neutral light |
| Performance | scenario-blender-animation | Key poses, frame spacing, arcs and real-time playback |
| Finish | scenario-blender-lighting-rendering | Eye highlights, shadow direction and final shot contrast |

## Build the performer

1. Inspect approved images and prior models. Lock proportions, age, silhouette, features, clothing and anatomy. Match several angles. When new views are needed, generate consistent studio references. A TripoSR reconstruction can guide shape. Use an existing suitable production character when revising a shot.
2. For new humans start with [MPFB](https://extensions.blender.org/add-ons/mpfb/). Fit the base and sculpt the likeness. Model the required anatomy, including healed limb contours where relevant. Check the hidden sides and remove unused geometry from the render mesh. Preserve good loops and rebuild weak areas. Give eyes, lids, lips and teeth physical depth. Build clothing and hair around the posed body.
3. Enable Rigify. Fit the metarig to the character, generate controls, bind the mesh and adapt weights for the actual anatomy. Test a deep lean, head turn, blink and asymmetrical smile. Repair pinching with weights and corrective shapes. Check the mouth corners and the eye seal up close. Use custom rigs for anatomy that needs them.
4. For a local MPFB 2.0.18 user extension and bundled Rigify, run the [smoke test](../scripts/check_character_rig.py) in a fresh process with standalone bpy or Blender in background mode. It generates an unsaved generic character and measures mesh displacement. If installed from another repository adapt the extension namespace. Verify actual production controls separately.

## Direct a five-second test

Before a longer character film, render a representative five-second beat at delivery frame rate. Give the character an intention, a change and a response. Start with a locked camera. Frame the face and the relevant contact together when possible. For a silent test omit narration and subtitles. Review the clip before committing to the full render.

- Use authorized performance capture or live reference when available. Retarget in a common rest pose, map only compatible joints and clean foot slides and hand contacts. Otherwise block by hand with stepped poses, refine breakdowns and then spline in sections. Disclose the source of the motion.
- Animate the support and weight shift, gaze, blink, brows, jaw and breathing on distinct beats. Push readable silhouettes and vary spacing. Preserve deliberate holds. Apply [secondary dynamics](direction.md#active-ragdoll-performance) to loose elements or impacts after the acting works.
- Check every contact in world space, inspect arcs and compare a silent playblast at speed with stills from the extremes. Correct intersections and dead eyes. Inspect the shot materials and motivated lighting in motion. Pack dependencies, reopen and verify frame count, duration and playback.
