---
name: motion-cinematic-documentary
description: Edit narrated vertical videos for TikTok, Reels, and Shorts using cinematic documentary techniques, B-roll, typography, and illuminated graphics. Use for cinematic documentary or cinematic motion requests and revisions to an existing edit in this style. Follow any explicit request for a different style.
---

# Motion Cinematic Documentary

Study the [silent ticket booth animation](references/preview.gif) to see how lighting contrast and typography direct attention. Work from the user's footage. Design scenes around the recording and stay within the requested scope. If the user asks only for a plan, deliver the plan.

## Build scenes from the narration

1. Check the source, duration, frame rate, framing, and audio. Listen to the entire recording. Mark word timestamps, shifts in the argument, gestures, pauses, and incomplete phrases at the edges. Trim clipped fragments without cutting complete sentences. Shift all affected cues by the same offset.
2. List the time, spoken phrase, point of focus, face position, visual action, and sound for each scene. Build the rhythm around the claims, explanations, examples, and consequences in the recording. Preserve the speaker's language, conversational tone, and meaning unless asked to translate.
3. Open on the speaker mid-speech. Reveal a two-line question through typography, then shift to the key number, object, or idea as the speaker names it. Skip logo intros and opening pauses.
4. As a starting point, give the speaker about half the running time, including shots with a panel above them. Split the rest between relevant B-roll and full-screen graphics. Shift focus every 2–4 seconds. Let strong expressions and gestures play unobstructed. Hold a panel longer when each keyword adds new information.
5. Give each important idea one meaningful visual action. A line might connect two causes, scissors might shorten a spending bar, or two objects might trade places in the same frame. Allow enough time to read the result before cutting away.

## Match the technique to the scene

| Scene | Direction |
|---|---|
| Question and date | Push in slowly. Reveal a bold sans serif phrase followed by italic serif type. Fill in a large outlined number. Use a brief glitch to introduce the title. |
| Audit checklist | Leave room above the speaker for a glass panel. Expand the frame, then reveal icons and labels on their spoken cues. Group details under their parent item. |
| Reaction | Cut to a concrete object. Reveal an emotionally charged word and strike it through in red if the speaker rejects it. Return to the face for a personal admission. |
| Comparison or location | Stack two photos in the vertical frame. Move the divider when the speaker introduces the second idea. For a relevant location, trace a route on a globe. |
| Problem and response | Animate the change over B-roll. Return to the speaker for the question, then show the response through a changing diagram. Omit numbers the source does not support. |
| Closing contrast | Hold the red banner and title in place. Swap in a similarly framed image on the word that signals contrast. Favor the speaker's face for a personal conclusion. |

## Composition and motion

- Work at 1080 × 1920. For landscape footage, follow the face with a smooth crop. Check moments when the speaker looks down, shifts position, or raises a hand. To make room for a panel, scale the footage proportionally, lower it, and blend the upper edge into a dark background. Keep eyes and mouth visible.
- Use deep blue #020917 for shadows, warm white #FFFFFA for text, cyan #79ECFF for focus, and red #FF404B for warnings, cuts, and contrast. Preserve natural skin tones. Use a subtle vignette and warm light on objects. Give glass panels a dark translucent fill, thin reflections, and a softly lit edge.
- Pair Arial Bold or another bold sans serif with Times New Roman Bold Italic. Use Impact for numbers and short titles. Aim for a main text width of 850–900 px. On a 1080 px wide canvas, start at 95–125 px for phrases and 140–175 px for a key word. Adjust for length.
- Keep one focal point at a time. Ease into position over 0.2–0.45 seconds, stagger related elements by 60–120 ms, then keep background movement subtle. Follow speech timing when it differs from these starting values. Use a 2–5 frame RGB glitch at 24 fps, a brief film burn between chapters, or a direct cut for reactions. Avoid repeated flashes.
- Choose relevant supporting footage or cinematic photo illustrations. For stills, animate the camera, lighting, and graphics separately. Avoid distorting faces. Distinguish illustrations from evidence. Never invent quotes, amounts, identities, or sources.
- Use short subtitle phrases of roughly 2–5 words. Set the active word in cyan and the others in white, with a dark shadow. Keep the phrase near x=515 and y=1470. Leave room for controls on the right and bottom. Hide the on-screen subtitle when a headline or diagram already conveys the same words. Keep the full transcript in the SRT.

## Audio and delivery

Keep the narration clear. Use quiet atmospheric instrumentals, soft piano, and sustained pads. Duck the music under speech. Match short clicks to icons and gentle sweeps to transitions. Reserve low impacts for major moments. Check speech clarity on a small speaker. Follow the user's music preference when specified.

For a full edit, export a 9:16 H.264 MP4 with stereo 48 kHz AAC audio. Match the source frame rate when appropriate. Preserve the full speech and leave a short tail if needed. Deliver a UTF-8 SRT and a JPG cover with a clear expression, a short title, and one visual accent. For limited revisions, change only what the user requested and save a new version.

Decode the full export. Check the opening and ending, every scene change, readability at phone size, and lip sync at several points. Link the files and disclose significant cuts, AI illustrations, or limitations. Follow project conventions for social captions. Keep hashtags out of subtitles.

## Optional Python helper

[cinematic.py](scripts/cinematic.py) draws visual layers on a 1080 × 1920 RGB canvas using Pillow and NumPy. Add this skill's `scripts` directory to your Python import path. If the default fonts are missing, set absolute paths to local fonts in the `fonts` dictionary before drawing text. This example uses `s` for bold sans serif and `i` for italic serif. Build the timeline, assets, narration, and export around the source recording.

```python
import cinematic as c

# t is the time in seconds from the start of the scene.
# The RGB frame already contains the footage.
c.panel(frame, t)
c.rise(frame, "First", 520, 260, 84, "s", t - 0.32)
c.reveal(frame, "priority", 520, 425, 130, "i", t - 0.64, col=c.blue)
c.karaoke(frame, t, [(1.0, "Start"), (1.32, "right"), (1.53, "here.")], 2.1)
```

Use `bar` for a banner, `glint` for a light sweep, and `burn(frame, t - cut_time)` around a cut. The `glitch` function returns a new frame. The drawing functions in the example modify the frame in place.
