# Multimodal Prompting, Apps, and Data Analysis

Patterns for non-text inputs/outputs, quick apps, and code-backed data analysis.

## 1. Cost and Speed Reality Check

Input modalities (text, images, audio) are relatively cheap for modern models to read. Output modalities differ sharply in speed and cost:

- **Fastest / cheapest:** Text (streams word by word; easy to stop early and iterate)
- **Moderate:** Speech / voice
- **Slower / costlier:** Images (generated all at once via diffusion; hard to stop mid-way)
- **Slowest / costliest:** Video

Practical rule: **do your brainstorming and prompt refinement in text first** before spending time and money on many image or video generations.

## 2. Using Images as Input

Images carry context that takes paragraphs to type (whiteboards, receipts, UI mocks, handwritten notes, sticky notes, gym equipment).

What works well:
- Reading clear printed text, receipts, and decent handwriting
- Interpreting diagrams, charts, whiteboards, and UI layouts
- Combining multiple images (for example, all whiteboard photos plus meeting notes) into one summary

Known limits:
- **Coarse visual reading:** Models can confuse visually similar objects (such as two similar pieces of equipment) and miss fine details.
- **OCR is not infallible:** Double-check numbers, names, and cursive archives when accuracy matters.

## 3. Prompting Image Generation

Describe images with clear visual structure instead of vague wishes:
- **Subject and action**
- **Setting / background**
- **Style / medium** (watercolor, anime, cyberpunk, editorial photo, isometric 3D, cinematic)
- **Lighting and mood**
- **Composition / aspect ratio**

Two practical shortcuts:
1. **Use a text model to write the image prompt.** Give your rough idea, edit the generated prompt's setting/character/mood/style details, then generate.
2. **Reverse-describe reference images.** Upload an image whose look you like and ask a text model how visual artists would describe its lighting, medium, framing, and palette.

For editing existing images, state the exact defects to fix (remove glare, clean rough texture, adjust aspect ratio) while preserving subject identity. For multi-panel characters or text inside images, use current-generation models that handle character consistency and legible typography well, and always inspect hands, text, and continuity.

## 4. Building Simple Apps and Mini-Games

Structure single-prompt app specs with three clear blocks:
1. **Goal:** What the app does and who uses it.
2. **Inputs:** Every action, click, field, or file the user provides.
3. **Outputs:** What changes on screen, what gets computed, or what the user receives.

Example:
```text
Goal: Build a browser-based fireworks simulator.
Inputs: User clicks anywhere on the canvas (plus an "Auto Show" and "Grand Finale" button).
Outputs: Colorful animated fireworks launched at the clicked point with dark night sky contrast.
```

Scope calibration:
- **Easy starting points:** Self-contained single-session tools with no external files or backend (Pomodoro timer, bill splitter, outfit picker, flashcard quiz, simple 2D game).
- **Harder (split into phases):** Multiplayer networking, live auth/payments, persistent multi-user state, real-time AI feedback loops.

Test the first version, list exact behavioral tweaks (for example "hide the answer key on the right until submitted"), and iterate.

## 5. Data Analysis via Code Execution

Whenever numbers, aggregations, trends, or charts matter, push the model to write and execute code rather than estimating in text.

Good prompt shape:
- Attach the raw CSV / spreadsheet.
- Ask a specific question plus a visual ("Which drinks had the biggest sales changes by month? Plot only the standout items.").
- Use cues like **"analyze the data carefully for insights"** when you want multi-step exploration (computing metrics, spotting outliers, choosing the best chart).
- Still **double-check key figures and conclusions**: code improves arithmetic accuracy, but the narrative interpretation can still hallucinate or overstate trends.

## 6. Three-Step Research-to-App Workflow

A clean chain for turning curiosity into a shareable artifact:
1. **Brainstorm the question (iterative):** Give your real context, get 3 to 5 candidate questions, give feedback across a few rounds, lock one sharp question.
2. **Run grounded research:** Add extra constraints and name desired source types (official reports for rigor, forums for lived experience). Verify key citations.
3. **Build an artifact from the report:** Attach the finished research report as context and turn it into a quiz, infographic, dashboard, or interactive tool.
