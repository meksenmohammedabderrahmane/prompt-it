# Tool Profiles: Image, Video, Voice, and 3D AI

Load this file only for visual, audio, video, or 3D generation/editing tasks. Remember: output generation is slow and expensive, so refine the prompt in text first.

## Image Generation (Scratch)

Always detect first: **generating from scratch** vs. **editing an existing reference image**.

### Midjourney
- Use **comma-separated visual descriptors**, never narrative prose paragraphs.
- Order: `subject, action/pose, setting, style/medium, mood, lighting, composition`.
- Put parameters at the end (for example `--ar 16:9 --style raw`) and exclusions via `--no` (for example `--no blurry, watermark, text, extra fingers`).
- Verify current version flags (`--v`) if the user asks for the latest release.

### DALL-E / Conversational Image Generators
- Natural descriptive prose works well.
- Describe **foreground, midground, and background** separately for complex scenes.
- Add `"Do not render any text in the image"` unless text is explicitly wanted.

### Stable Diffusion (SD 1.5 / SDXL)
- Use weighted syntax like `(keyword:1.2)` where emphasis matters.
- Always emit **two separate blocks**: `Positive Prompt` and `Negative Prompt`.
- Note setup outside prompt: CFG roughly 7 to 12, steps 20 to 30 for drafts and 40 to 50 for finals.

### Flux / Stylized Models (incl. SeeDream)
- **Flux:** Responds well to clean natural language; less need for heavy `(word:weight)` syntax.
- **SeeDream / stylized generators:** Lead with art style (anime, painterly, cinematic), then scene and mood, plus a short negative prompt.

## Reference Image Editing (Delta Only)

When the user says "change", "edit", "fix", "rotate", "swap", or attaches an image:
1. Remind them to **attach the reference image first**.
2. Describe **only the delta** (never re-describe the whole image from scratch):
   - **Keep identical:** subject identity, face/hair, outfit, background, lighting, framing.
   - **Change only:** exact edit (angle, color, object removal, glare fix, aspect ratio).
   - **Intensity:** subtle / moderate / major.
   - **Do not introduce:** new objects, style shifts, extra text, altered anatomy.
3. Add tool note if relevant (for example img2img denoising `0.3` to `0.6` in SD, or edit endpoint vs. generate endpoint).

## ComfyUI (Node Workflows)
- Ask which checkpoint family is loaded (SD 1.5, SDXL, Flux, other) before finalizing syntax.
- Always output **two separate blocks**: `POSITIVE PROMPT` and `NEGATIVE PROMPT`. Never merge them.
- Keep SD 1.5 blocks concise (under ~75 tokens); use natural language on Flux.
- Include optional setup note (sampler, CFG, steps, resolution divisible by 64).

## Video AI (Sora, Runway, Kling, LTX Video, Luma Dream Machine)
- Direct it like a single film shot: **subject + motion + setting + lighting + lens/style + camera movement**.
- **Camera movement** is the biggest lever: static, slow dolly-in, tracking shot, pan, tilt, or crane.
- Specify shot duration and pacing/motion intensity concisely.
- **Kling:** Describe body mechanics clearly for realistic human motion.
- **LTX Video:** Keep visual prompts short and explicit about motion intensity and resolution.
- **Runway / Luma:** Reference concrete film lighting, lens feel, and color grade.

## Voice AI (ElevenLabs and TTS)
- Vague prose descriptions rarely steer delivery well.
- Specify **emotion, pacing, speech rate, pauses, and stressed words** directly.
- Mark emphasis and pause timing cleanly (or use supported SSML/audio tags where the tool allows them).

## 3D and Game AI (Meshy, Tripo, Rodin, Unity AI, Blender)
- **Text-to-3D (Meshy, Tripo, Rodin):** Specify `style (low-poly / stylized / photoreal) + subject + key features + material/texture + intended export (GLB/FBX/STL)`. Add negative terms (`no background, no base, no floating parts`). For riggable characters, specify **A-pose** or **T-pose**.
- **Unity AI:** Be explicit about Editor target (docs query vs. automated Editor action vs. C# script) and asset constraints (resolution, palette, loop vs. one-shot).
- **Blender Python scripts:** Specify Blender version assumptions, exact object/material names, and `"apply to selected object"` vs. `"entire scene"`.
