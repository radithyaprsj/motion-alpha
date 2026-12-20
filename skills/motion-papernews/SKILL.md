---
name: motion-papernews
description: Edit narrated vertical videos for TikTok, Reels, and Shorts using editorial collage, print typography, and graphics timed to speech. Use for Paper News, animated newspaper collages, or revisions to an existing edit in this style. Follow any explicit request for a different style.
---

# Paper News for narrated video

Keep the typography, print texture, palette, and clear voice consistent. Design a fresh opening, central object, camera movement, and ending for each story. Follow the user's brief. For a limited revision such as a music swap, leave everything else intact. If the user asks only for feedback or a plan, deliver just that.

## Find the visual idea before rendering

1. Check the source duration, orientation, gestures, face position, and audio. Transcribe with word timestamps. Listen again to names, numbers, technical terms, and unclear passages. Preserve the speaker's language and conversational style unless asked to translate.
2. Write one sentence describing what the viewer understands by the end that they didn't know at the start. Mark questions, actions, turning points, pauses, and answers. Choose a specific object, place, or gesture that can show the change. Give a revealing facial expression time to register.
3. Imagine two openings with different actions and viewpoints. Choose the one that communicates the idea most quickly and accurately. Start with the speaker's voice. Make the conflict, question, or consequence clear within the first 1–3 seconds, even on mute. A headline may draw on the ending if it preserves the context. Avoid routinely placing a paper panel above the speaker. Frame footage as a card only when the card has a role in the story.
4. Review up to three recent Paper News clips with different narratives in the current project. Use final scene plans or previews when available. Compare the opening action, speaker's role, main object, camera path, transitions, and ending. If swapping the title and colors would leave the same sequence, rethink the action. Without previous clips, ask whether the concept would fit an unrelated topic unchanged. Anchor generic moments to a specific word or gesture.
5. For a new production, save a scene plan in `work/<version>/plan.md` inside the clip folder, or update the existing plan for that version. Record the opening concept, main change, and output filename. Use the following fields or their equivalent. Reconcile the plan with the final cut so the next production can reference it.

| Time and speech | Viewer takeaway | Object before → after | Viewpoint, focus, and transition | Audio cue |
|---|---|---|---|---|
| Timestamped phrase | One idea | An action that shows the change | What the eye follows and where it lands | Word, pause, or sound effect |

## Direct the motion

- **Pacing and speaker.** Time the key action to the word that changes the meaning. Every 2–4 seconds, consider shifting focus, cutting, or holding the shot. At a turning point, try stopping the graphics and returning to the speaker's gaze. Let the purpose of each scene determine face time. End when the answer is clear or the emotion has landed.
- **Viewpoint and continuity.** An overhead angle helps viewers compare objects. A level view shows height or an obstruction. A close-up can reveal the cause. Move when there is something new to see. Match a gesture, line, shape, or direction of travel across cuts. Keep the camera still when the object already tells the story.
- **Assets and depth.** Choose relevant photo cutouts, objects, newspaper clippings, ink, charts, or B-roll. Give paper a purpose, such as recording, concealing, or revealing a change. Vary how lists appear. When moving the camera, let foreground objects pass faster than the background. Keep eyes, mouths, numbers, and essential text visible.
- **Lift and weight.** Lift an object when someone selects, pulls, or touches it. Give one action visual priority. Widen and soften the shadow as the object rises. Tighten it on landing, then hold still for reading. For light paper at 1080p, try a 20–35 px lift, a 3–6° tilt, and a 0.2–0.35 second descent. Adjust for material, pivot, and force. Avoid making every object float at once.
- **Charts and evidence.** Use a chart when the relationship between numbers matters. Keep units, scale, and baselines comparable. Animate each change as the speaker says the number. Show qualitative changes through visible changes in state. Label added examples as “Example” or “Illustration” in the video's language. Distinguish AI illustrations from original evidence. Never invent numbers, quotes, sources, or outcomes.

## Case study · The time card

In a story about repetitive work, the camera pulled back from the speaker to reveal a time card. Each “tomorrow” brought back an identical worksheet to show repetition. Three stages of improvement then transformed a single report. Eight blocks folded down to four and then two, keeping the width of each unit fixed. That visual answered the opening question.

Carry the connection between speech and action into new stories. In a story about mishearing someone, a word in a note could change as the recording plays back. For a story about a queue, start behind the last person and move sideways to reveal the bottleneck. Choose actions the recording supports. Avoid reusing the time card, desk, magnifier, and stopwatch sequence simply because those assets are available.

## Visual identity and subtitles

- Study the [silent ticket animation](references/preview.gif) for depth, pacing, and shifts in focus. Compose a new scene for the user's footage. Keep the editorial tone calm and precise. Avoid engraving effects.
- Start with ink #11192A and paper #F5EDDA. Use red #D9362E for emphasis and gold #FFC534 for focus. Vary chapters with blue #174CC2, green #006250, mint #8DE3C1, or orange #FD673D. Limit each scene to one or two dominant accents.
- Use large serif headlines in white on dark backgrounds or ink on paper. Highlight a key word in yellow or underline it in red. Keep the headline short and distinct from the transcript.
- Use at most two short subtitle lines. Highlight the active word in sync with speech while holding the phrase in place. Add a dark backing if needed. On a 1080 × 1920 canvas, start near y=1475. Leave room for controls on the right and descriptions below. Check at phone size.

## Review before export

- Compare scenes side by side. If different ideas use the same layout and entrance, change the action or viewpoint. Keep deliberate repetition that shows routine, supports a comparison, or recalls the opening.
- Preview the opening, key transition, and ending at phone size on mute. The setup, change, and result should be recognizable. Simplify any paper effect that draws attention away from the idea. Check cutout edges, framing, contact shadows, text collisions, and space for controls.
- Play with sound. Check speech, gestures, numbers, subtitle timing, and music edits. Match sound effects to physical actions. Try silence or lower the music when the argument turns. Fix issues before the full render. Wait for preview approval only if requested.

## Audio and delivery

- Keep the voice clear. Use paper, marker, or stamp sounds sparingly. If appropriate, start with a quiet orchestral bed about 14–18 dB below the voice. Duck the music under speech and check by ear.
- Use music provided or authorized for the project. If the requested track is unavailable, keep a clean voice master and mention the limitation.
- For a full edit, export a 1080 × 1920 H.264 MP4 with 48 kHz AAC audio and a separate SRT file. Keep the full narration unless asked to trim it. Save a new version without overwriting the source. For music-only revisions, use the clean voice master and copy the video stream.
- Decode the entire export. Check duration, audio sync, and SRT timing. Link the MP4. If asked for a social caption, write a hook, main point, question, and relevant hashtags in the speaker's voice. Follow the requested tone and hashtag conventions. Keep hashtags out of subtitles.

## Optional Python helper

[paper.py](scripts/paper.py) creates textured edges and shadows that respond to the height of an object. Use Pillow and NumPy. Add this skill's `scripts` directory to your Python import path. Create the object once, then animate its position and height to the narration. Position and lift are in pixels. Rotation is in degrees.

```python
from PIL import ImageDraw
import paper

card = paper.sheet((760, 420), seed=4)
ImageDraw.Draw(card).line((60, 130, 700, 130), fill="#11192A", width=6)

def draw(frame, t):
    # t is the time in seconds since release. The frame is an RGB canvas.
    lift = 32 * (1 - min(1, max(0, t / 0.28))) ** 2
    paper.place(frame, card, (540, 860 - lift), angle=-lift / 8, lift=lift)
```

This example draws one layer. Build the timeline, content, and export around the source recording.
