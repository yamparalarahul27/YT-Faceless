# Faceless tech YouTube workspace

Channel: https://www.youtube.com/channel/UCoACCH1y8abRcXLLlkTB25w

## Confirmed direction

- Explain the **WHY behind tech**, using faceless videos.
- Explore [Daniel White's sprite-stacking](https://github.com/danielwh2/sprite-stacking) as a tool for creating visuals for these videos.
- Use [Yamparala-Letterboxd](https://github.com/yamparalarahul27/Yamparala-Letterboxd) for work, references, tracking, and agent continuity.
- Defer cleanup of the old project.

Sprite-stacking is a visual tool choice, not a confirmed first episode topic. The channel may cover any technology topic.

## Start here

- [Production tracker](TRACKER.md): current work and next actions.
- [Agent handoff](HANDOFF.md): current state, decisions, and unresolved details.
- [Sprite-stacking research](research/sprite-stacking.md): source capabilities and proposed video use.
- [Episode template](episodes/TEMPLATE.md): copy into a new episode directory when a topic is selected.

## Production preferences

- Format: YouTube Shorts. Proposed target: 45–60 seconds.
- Narration language: English.
- Voice: Michael (local Kokoro am_michael), selected by the owner after an A/B sample comparison. The Chatterbox clone remains available as an alternative.
- Chatterbox setup and reference were recovered; the current episode switches to the selected stock narrator.

## Proposed production workflow

1. Pick a specific WHY question and the viewer's takeaway.
2. Research the causal explanation and record sources for claims.
3. Write the narrative: hook, question, mechanism, tradeoff, payoff.
4. Storyboard each beat with narration and a visual that explains it.
5. Create reusable sprite assets where they clarify objects, layers, or movement; use diagrams and text where clearer.
6. Compose scenes, voiceover, music, and captions in a video workflow selected for the episode.
7. Review technical accuracy, pacing, readability, audio, and attribution; export and log the output.

## Storage conventions

Use `episodes/<slug>/` for brief, research, script, storyboard, and render instructions. Keep small source assets and scripts in Git. Store large renders externally and record their locations. Preserve source URLs, upstream revisions, and license notices when using third-party material.

## Details still to decide

Audience, visual references, final runtime, and final production refinements remain open. HyperFrames is used for the first video. First topic: why Jensen Huang returned as NVIDIA CEO and what to expect next; see episodes/jensen-huang-comeback/BRIEF.md. Channel contents could not be retrieved during initial research.

First rendered Short: [project and reproduction notes](videos/jensen-huang-comeback/README.md).
