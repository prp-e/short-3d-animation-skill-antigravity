# Short 3D Animation Skill

Turn a photo or an idea into a narrated Blender short with a matching subtitle track.

The [character studio](references/character-studio.md) coordinates seven specialist skills through one request. Start new humans in MPFB, sculpt and rig with Rigify, then test five seconds of acting before production. The direction is inspired by Zack D Films. Stage an original scene, reveal the mechanism in close-up and follow its physical consequences. Characters, props, lights and cameras share one 3D space. See the [directing notes](references/direction.md) for examples.

Codex adapts the set, controls and animation to each story. The [Blender helpers](scripts/rigging.py) handle mechanical chains, hinge pivots, skin binding and camera moves. Organic characters still need fitted bones, vertex weights and performance animation.

## Install

Clone this repository into the skills directory under your Codex home and start a new session.

From that directory, run the following command.

```text
git clone https://github.com/prp-e/short-3d-animation-skill.git
```

## Try it

> Use $short-3d-animation-skill with my photo to make a 45-second story about an illustrator rediscovering her craft, with a female English narrator and captions.

> Use $short-3d-animation-skill to explain why a lamp casts a shadow in 20 seconds, generating all the references and using a male narrator.

## Setup

The helpers use portable Python paths and argument lists so they can run wherever compatible builds of the dependencies are available.

The production smoke test ran on macOS with a local PLY runner and Blender's Python module, while Windows and Linux remain unverified.

Use a Codex environment with image generation and reference editing enabled for the visual preparation step.

Keep [TripoSR](https://github.com/VAST-AI-Research/TripoSR), [Blender](https://www.blender.org/download/) and [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx) in their own compatible environments to avoid native library conflicts.

Install Python 3.10 or later with Pillow for export, put FFmpeg with libx264 and ffprobe on PATH, and choose a local bold TrueType font.

For local speech, install kokoro-onnx and NumPy in the voice environment and download matching model and voice files from the linked project.

You can skip Kokoro by supplying any TTS engine's full-duration 16-bit PCM WAV with pauses aligned to the same cues.

## Default production workflow

Use supplied images to preserve identity in isolated transparent 3D renders. Optionally run TripoSR for shape guides. Rebuild selected assets with new topology in Blender, transfer textures and rig the rebuild. Stage them in a furnished environment, animate physical contact, light the response and cut to the reaction. See [reconstruction and fitting](references/reconstruction.md) and [character direction](references/direction.md).

### Reconstruct the subjects

Run the commands from the repository root with a fresh project folder outside it. Use the Python environment for each tool. For a small working example, generate a standing table lamp and a separate piano sustain pedal with a raised brass tread. Show the complete side profile of the pedal with the free end on the left. Leave transparent margins. Save them as `../film/lamp.png` and `../film/pedal.png`.

```text
python scripts/mesh.py "<TripoSR>/run.py" ../film/lamp.png ../film/lamp --python "<TripoSR Python>"
python scripts/mesh.py "<TripoSR>/run.py" ../film/pedal.png ../film/pedal --python "<TripoSR Python>"
```

For a compatible custom runner that accepts `--out` and `--resolution` and writes a stem-matched PLY, pass its script path and add `--ply`. Use the printed mesh path. Each run writes an adjacent JSON file with hashes of its input and result. Keep the two files together. Reuse an existing verified pair when revising a scene.

### Rig and stage

Start with key poses or cleaned motion capture. Add [secondary motion](references/direction.md#active-ragdoll-performance) where it supports the acting. A [Python helper](scripts/joint_dynamics.py) adds bounded follow-through to posed joints. Bake the result into Blender for playback without an add-on.

[The pedal example](examples/pedal.py) takes two real reconstructions. It fits each single-mesh asset to the room, deforms the raised tread, changes the lamp spill and cuts between the room and the control. This direct deformation example demonstrates timing only. Production uses a fresh Blender rebuild. It is a silent six-second prop exercise at 720 × 1280. Start in a fresh Blender process because the script resets the open scene.

```text
blender -b --python-exit-code 1 -P examples/pedal.py -- ../film/lamp.png ../film/lamp/0/mesh.glb ../film/pedal.png ../film/pedal/0/mesh.glb ../film/scene.blend
blender -b --python-exit-code 1 -P scripts/review.py -- ../film/scene.blend ../film/check 77 104
```

With standalone bpy, run the Python scripts directly using the same arguments after `--`. The sample assumes Z up, a lamp facing the camera and a pedal running along Y before a −90° turn. Adjust `--lamp-yaw` and `--pedal-yaw` in degrees to suit the input. Check the hinge, cord attachment, feet and table contact before rendering. For multi-part objects, import the entire hierarchy with [import_subject](scripts/reconstruction.py) and fit each control in your scene script.

For a full film, use rebuilt characters and props, rig the body and synchronize the action to the recorded narration. Use the user's resolution and duration or the skill defaults. The separate [stage helper](scripts/stage.py) is only for inspecting one mesh in a fresh session.

### Narrate and export

Prepare a project-specific timeline using [the example format](examples/story.json). Match the frame rate, duration and resolution to the production scene. Synthesize the speech before finalizing animation. Select `am_michael` for male English or `af_heart` for female English. If a cue runs long, revise timing and regenerate before rendering.

```text
python scripts/voice.py ../film/story.json "<model.onnx>" "<voices.bin>" ../film/voice.wav --voice am_michael
blender -b ../film/scene.blend -a
python scripts/finish.py ../film/story.json ../film/frames ../film/voice.wav "<bold-font.ttf>" ../film/film.mp4
```

The exporter burns the spoken cues into the video, checks streams and frame count, decodes the MP4 and writes a matching SRT beside it. To export just captions, run `python scripts/story.py ../film/story.json ../film/captions.srt`.

## Optional procedural camera and mechanics test

The six-second [workshop](examples/workshop.py) builds a furnished set, a two-bone lamp arm, a swivel carrying a real light, a rolling ball and three cameras. It uses procedural geometry and runs without image generation or TripoSR. The [speech timeline](examples/shadow.json) drives the cuts. Build in a fresh Blender process because the script resets the open scene.

Run from the repository root. Replace the example work paths with a new production folder outside the skill. The workshop creates its destination folder. Use a separate frames folder per production.

```text
blender -b --python-exit-code 1 -P examples/workshop.py -- ../workshop/scene.blend
blender -b --python-exit-code 1 -P scripts/review.py -- ../workshop/scene.blend ../workshop/check 42 161
```

With standalone bpy, use these equivalent commands.

```text
python examples/workshop.py ../workshop/scene.blend
python scripts/review.py ../workshop/scene.blend ../workshop/check 42 161
```

Review renders the first and last frames, camera cuts and supplied event frames with up to two neighbors on either side. Choose a new check directory each time. Inspect the ball stopping at frame 42, the cuts at 55 and 109 and the follow-through near frame 161. Check that the shadow travels while the ball stays planted.

To make the narrated preview, use the voice environment, Blender and the export environment in order. The sample uses 720 × 1280 for speed. For a new story use the requested resolution or 1080 × 1920. Generate and time the speech before committing to the camera moves.

```text
python scripts/voice.py examples/shadow.json "<model.onnx>" "<voices.bin>" ../workshop/voice.wav --voice am_michael --speed 1.08
blender -b ../workshop/scene.blend -a
python scripts/finish.py examples/shadow.json ../workshop/frames ../workshop/voice.wav "<bold-font.ttf>" ../workshop/film.mp4
```

Adapt the example for a new production by changing the geometry, subjects, joints, poses and shot timing together. Its contact frames assume the supplied six-second timeline. In a project script import the helpers from the installed skill's scripts directory.

## Tests

Run `python -m unittest discover -s tests` to check cue boundaries, subtitle timing and simulated runner calls in paths containing spaces without downloading any models.

With standalone bpy installed the same command also checks GLB and PLY import, packed references, skin deformation, lamp attachment, rolling contact and camera cuts in a fresh process. The Blender tests reset the scene. The workshop was tested with bpy 5.3.1 on macOS.

## Limitations

A single image leaves hidden surfaces uncertain, so inspect side views and rebuild missing geometry before animating wide turns.

The repository includes scripts and sample timelines. Generate your own PNGs or supply existing references for the reconstruction example. Personal reference photos, trained weights and finished client projects stay outside it.
