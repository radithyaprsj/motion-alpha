![Motion Alpha](docs/motion-alpha.svg)

**Two Codex skills for editing narrated vertical videos.** Paper News uses cutouts, print textures, and animated charts to explain an idea. Cinematic Documentary uses lighting, typography, and the timing of each cut to guide the viewer’s attention.

## One story, two styles

> Three booths. Why the wait? Only one is open.

| [Paper News](skills/motion-papernews/SKILL.md) | [Cinematic Documentary](skills/motion-cinematic-documentary/SKILL.md) |
| :---: | :---: |
| ![Three tickets fan out. Two get a CLOSED stamp and one gets an OPEN stamp.](skills/motion-papernews/references/preview.gif) | ![Two shutters close as the camera moves toward the illuminated center booth.](skills/motion-cinematic-documentary/references/preview.gif) |
| The tickets spread out. The stamps reveal the answer. | The shutters drop. The light draws your eye to the open booth. |

Both silent demos tell the same fictional story. See [the Python script](examples/preview.py) to explore how each animation works.

## Installation

1. [Download the ZIP](https://github.com/radithyaprsj/motion-alpha/archive/refs/heads/main.zip) and extract it.
2. Copy either or both folders from `skills/` into `.agents/skills/` in your video project. Keep the entire folder, including `agents`, `references`, and `scripts`. If a skill with the same name already exists, review your local changes before replacing it.
3. Open the project in Codex, attach your footage, and try one of the prompts below.

```text
video-project/
└── .agents/
    └── skills/
        ├── motion-papernews/
        │   ├── SKILL.md
        │   ├── agents/
        │   ├── references/
        │   └── scripts/
        └── motion-cinematic-documentary/
            ├── SKILL.md
            ├── agents/
            ├── references/
            └── scripts/
```

Use footage, music, and artwork you have permission to use. Make FFmpeg and ffprobe available for video export and quality checks. Transcription depends on the tools available in your environment.

## Try it with your footage

**Paper News** works well for processes, routines, and changes in numbers. When previous edits are available, the skill compares them to the new concept to avoid repeating the same opening or camera moves.

```text
Use $motion-papernews to turn this recording into a 60-second vertical video.
Show the main problem in the first three seconds.
Use one object from the story to show what changes.
Keep the original voice and export an MP4 and an SRT file.
```

**Cinematic Documentary** works well for interviews, personal stories, and explanations that rely on expression and atmosphere.

```text
Use $motion-cinematic-documentary to edit this interview.
Hold on the speaker’s face as they describe making the decision.
Cut to B-roll to show what happened next.
Export a vertical MP4, a JPG cover, and an SRT file.
```

Both skills guide Codex through scene planning, motion timing, and export checks. To review the concept before rendering, add “Only create a scene plan” to your prompt.

## Run the demos locally

From the repository root, use Python 3.10 or later with an active virtual environment.

```sh
python -m pip install -r requirements.txt
python examples/preview.py
```

This regenerates `references/preview.gif` in each skill folder. The demos use Pillow, NumPy, and local fonts, so the lettering may vary across devices. If a font is missing, set absolute paths in the `fonts` dictionary in [cinematic.py](skills/motion-cinematic-documentary/scripts/cinematic.py). Use bold sans serif for `s`, `h`, and `c`, italic serif for `i`, and monospace for `m`.

You can also import [paper.py](skills/motion-papernews/scripts/paper.py) and [cinematic.py](skills/motion-cinematic-documentary/scripts/cinematic.py) independently to draw layers on a 1080 × 1920 RGB canvas. Each `SKILL.md` includes a working example. The full edit uses the timing, footage, and audio from your recording.
