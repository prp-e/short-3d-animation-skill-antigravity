# Directing a short 3D explainer

## Translate a fact into action

Start from an observable puzzle. In the procedural [camera exercise](../examples/workshop.py) a ball rolls to a stop. Its shadow keeps moving. The camera moves from the room to the articulated light and back to the stationary ball. The resting ball gives the eye a reference for the shadow's travel.

For a cat-in-a-box thought experiment, build a period study with a bench, books, a latched box and a detector. Let the cat track the lid, shift weight onto its paws and flick an ear as the latch clicks. Follow the signal from the detector into the imagined alternatives. Return to the same bench and frame the observer's reaction. Present the alternatives as a visualization of the model. Do not imply that consciousness causes a quantum outcome or that a real cat was used.

Use public references when helpful for mechanics, material detail, lighting or shot rhythm. Keep designs, blocking and narration original. Check asset licenses before reuse and retain source links and required credits. Avoid copying a creator's footage, branding or voice.

## Study motion before blocking

When a clip is supplied, inspect playback and sample both sides of important cuts. Record the time, framing, moving joint, contact point, material response and resulting state. Separate camera travel from subject motion using a stationary landmark. State any gaps in access. Use observations to design original staging and timing.

The [public parka explainer](https://www.youtube.com/shorts/4TXBRQ-3oZw) illustrates these choices. Times are approximate. The Blender techniques below are suggestions for achieving the visible effects.

- **0–4 s.** The opening stays close to the tool and material, briefly widens to locate the worker by the water, then returns to the hands. Stage a clear contact pose first. Let the audience see what changes before reframing.
- **4–10 s.** A flexible length changes shape as the grip moves. A face and both hands share the frame as the material expands. Pin the grasped points to hand controls, let the loose span trail, and drive expansion with a shape key. Coordinate breath, eyelids and hand tension. Keep the work surface steady during the tool stroke.
- **10–17 s.** The view moves to a rack, then an overhead work surface and a close seam. Use a consistent edge or axis to carry the viewer between operations. Give thin objects contrast against the surface. Advance the seam at the actual tool position and let the free section follow.
- **17–24 s.** A wider shot shows the garment settling over the body. A close insert isolates the fastening, then the camera pulls back to reveal the boat. Fit cloth around the moving shoulders, constrain the fastening to its attachment points and preserve tension in the wide shot.
- **24–26.4 s.** The camera closes in as water splashes against the garment. A cutaway shows the protected interior before a quick return to the opening setup. Time the impact to the moving surface, hold the proof briefly and use a visual return when a loop suits the story.

Block the action with a fixed camera first. If the motion only reads during a zoom, improve the poses and contact. Then add the camera move and compare the action at normal speed with captions hidden. Adapt the rhythm to the new subject.

## Character-led stories

Use the following fictional short as a performance reference. Carry its methods into the current story while respecting the requested cast, style and running time. If the installation includes `references/local-performance.md`, use its private shot guide to inspect the relevant clips and rigs locally. Keep all media, paths, project identifiers and personal details out of shared work. The guidance below also works without the files.

### Keep the same person across scenes

Choose an approved neutral view and the approved Blender character as the identity reference. Reuse that mesh, texture, rig and expression controls when possible. For a change of wardrobe, age or anatomy, supply the approved view to the image editor, limit changes to the story beat, then model the variant and adapt the approved topology to the new form. Record intentional changes by scene. Keep a separate reference for each recurring character.

Compare matching crops from the opening, midpoint and payoff at the same head size. Check eye spacing, jaw, hairline, skin tone under neutral light, proportions and distinguishing features. Check the character again under the shot lighting. Test projected textures at both ends of a camera move. If a turn reveals stretched features, repair the projection or fit an additional approved view before rendering.

### Direct the performance

For a seated close-up, weight overlapping regions along the pelvis, spine, chest, neck and head. Test a deep nod and a sideways lean with the pelvis planted. Localize blink, mouth and smile shapes to the face so the back of the head stays still. Time the mouth to the recorded syllables and leave room for a silent response. For an embrace, hold the contact points while the torso moves and the grip tightens. Use separate rigs if the characters must pull apart.

Cut from a face to the object it follows, show contact, then return to the reaction. In a touchscreen insert, flex the toe into the screen, trigger feedback at contact and show the result as the foot withdraws. Check the frame before contact, the contact frame and the release from a side view as well as the shot camera. Match scale, screen direction and prop state when returning to the wide shot.

### Light the change

Compare a warm domestic scene, a cool clinical scene and a return to warmth. Motivate the change with windows and practical lights. Preserve readable skin tones, eye highlights and separation from the background. When a lamp switches on, key its emission, spill on nearby surfaces, shadows and the character’s response from one contact event. Keep the new light state across cuts. Compare the rendered frames before and after the cue with the final grade at phone size.

### Example of a physical payoff

For a fictional lighting-company story, start on the glowing lamp. Show the inventor in her room, follow her gaze down the cord to the hard-to-reach switch, then match the switch to a piano pedal. Cut close as her shoe presses the tread. Let the click, warm light on the walls and her expression land in sequence. Reuse that same lamp in a phone recording and in the final shot beside outgoing parcels. Keep invented sales figures and biography clearly fictional.

- Fit the skeleton to the character's actual anatomy. Preserve limb differences consistently across reference edits, silhouettes, wide shots and inserts. Show the person's choices, craft and agency. Avoid adding limbs, prostheses, pain or a backstory the user did not specify.
- For a seated performance, anchor the pelvis to the cushion, distribute the lean through spine, chest and neck, lead turns with eye focus and let hair settle afterward. Use localized smile and blink controls. Let the reaction hold long enough to read.
- For the pedal insert, reconstruct and rebuild the shoe and pedal separately. Pivot at the ankle, place the sole on the tread and drive both together through compression. Keep the pedal base planted. Release the shoe as the tread returns. Match the room's floor, light direction and footwear when using a separate close-up rig.
- The [pedal example](../examples/pedal.py) demonstrates the prop deformation and lighting cue. Add the character and contact performance for a complete story. Use the same lighting change throughout the set, including shadows and reflected light.

## Make the set hold up during a move

- Work in metres. Decide where the floor and contact surfaces are before posing subjects. Build the camera-facing returns on walls, thickness on lids and visible interiors. Dress the room with objects that explain who uses it.
- Let a near edge pass the lens during a dolly. Give the main action value and color separation from the distant set. Use bevels, variations in roughness and modest wear where hands touch. Match reflections and shadows to windows and practical lights.
- Frame faces and contact points clear of subtitles. Start with a moderate wide lens for geography, move closer for action, then isolate the mechanism with a longer lens. Adjust for sensor fit and vertical cropping. Focus on the contact plane, then shift to the reaction. Watch the entire move for clipping.
- For an internal view, cut or animate a section of the actual mesh. Shade its exposed surfaces. Track one moving part through the transition so the viewer can follow it back outside.

## Put controls where motion originates

Import [rigging.py](../scripts/rigging.py) in a project-specific Blender script. The [example](../examples/workshop.py) shows the import path and control setup.

- Use `pivot` on unanimated parts to place a hinge at the axle. Use `linkage` for rigid chains with one section per pair of joints. Apply scale and align meshes in the rest pose first. Use `follow_tip` to attach a separately rotating tool or light. Parent small details, cables and highlights to the correct moving part.
- For bodies, fit a species-appropriate skeleton and use painted or computed weights. `bind_skin(mesh, rig, influences)` accepts one mapping per vertex, such as `{"Upper arm": 0.7, "Forearm": 0.3}`. It normalizes supplied weights on an unbound mesh. Inspect bending shoulders, jaw, wrists, paws and spine at extreme poses. Repair collapsed volume and stray weights. Test eye targets and eyelid shapes before facial close-ups.
- Plant feet with IK during support. Shift the pelvis before a reach. Match hand and prop transforms on the grip frame, animate constraint influence while preserving the world transform, then release with matching velocity. Delay flexible parts and let heavy items settle. For wheels and balls, check distance traveled against radius times angle in radians.
- Drive secondary changes from the same event. A switch moves under the finger, a bulb brightens, the cast shadow changes and the eyes react. Tie sound to contact. Keep stillness where it provides a reference.

## Active ragdoll performance

Use this optional secondary pass after blocking the acting or when the user requests ragdoll motion. Block purposeful poses first, then let individual joints lag, overshoot and settle according to their mass and support. Match the degree of exaggeration to the story. Keep a quiet reaction subtle. For a broad action, make the preparation and change of direction clear in silhouette.

1. Fit the skeleton to the rebuilt anatomy. Establish the seat or planted feet, pelvis and spine. Separate the chest, clavicles, neck, head and visible limb joints. Give each performer independent controls, including during an embrace. Check the skin at extreme bends. Reserve shape keys for local expressions and corrective deformation.
2. Block the shift of weight, leading gesture, contact, recoil and recovery. Let the gaze anticipate a turn and the shoulders counterbalance it. Pause where a decision lands. Avoid rotating every bone by a fraction of one curve. Give hair, clothing and hanging props their own delayed response.
3. Bake each driven axis at the delivery frame rate. Use continuous radians around a consistent axis. For a child, supply local pose targets and the parent's evaluated absolute angle on that axis. Reset at discontinuities and preserve velocity through continuous action. Start with 2.5–4 Hz and damping ratios of 0.55–0.8 for a responsive head. Try a lower frequency for loose attachments. Tune against playback.

With the scripts directory on the Python path, this example bakes one local axis on a fitted pose bone. The input tracks start at the same frame. Use a single rotation mode throughout the action.

```python
from joint_dynamics import driven_joint

fps = scene.render.fps / scene.render.fps_base
angles = driven_joint(neck_targets, fps, frequency=3, damping=0.68,
                      limits=(-0.45, 0.55), parent=chest_angles, carry=0.3)
neck.rotation_mode = "XYZ"
for frame, angle in enumerate(angles, start=first_frame):
    neck.rotation_euler.x = angle
    neck.keyframe_insert(data_path="rotation_euler", index=0, frame=frame)
```

[The motor](../scripts/joint_dynamics.py) integrates one axis at a time. For a pendulum with zero pointing down, set gravity to gravitational acceleration divided by effective length in matching units. Pins map zero-based sample indices to local angles and clear angular velocity. A pinned angle alone cannot hold a moving limb in world space. Use IK or measured contact corrections after the bake. Check the actual sole and tread, fingertips and grip, or seat and hips through approach, loading and release. For uncontrolled falls or interacting bodies, simulate constrained rigid proxies with collision shapes, transfer the result to the rig and bake it.

Review a fixed-camera pass without captions at normal speed and in slow motion. Verify distinct joint timing, stable supports, readable expressions and a clean settle. Check silhouette and texture seams at maximum excursion. Compare matching frames with the earlier performance when revising a shot. Recheck contacts with the final camera and sound.

## Inspect the result

Check the action with sound and text off first. Can you tell what moved, what caused it and what changed? Scrub the frames either side of every cut, impact, grip and release. Confirm camera continuity, stable scale, clean silhouettes and credible contact. Compare the saved scene with the final composite at those frames. Review the export at phone size with audio on.
