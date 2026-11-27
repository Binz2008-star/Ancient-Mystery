# ADR-001 — Reuse rather than rebuild

Decision: adapt Robin-Content-Engine-v2 selectively. Do not fork its gaming workflow wholesale. Keep Ancient-Mystery independently deployable and use separate channel IDs, tokens, configuration and storage.

## Directly inspected upstream files (blob SHA)
- tts.py d5f38b201255cc7f98fa3a5fff0a420caf4eb958: Edge TTS VoiceGenerator with retries; external service terms and availability require verification. Prefer a licensed local TTS alternative if appropriate.
- video_editor.py f987ed476c72f70a5deaefd54a98f003bdeae6c9: MoviePy ShortsRenderer; existing footage + narration, not a text-to-video generator.
- captioner.py 710f8515863a3fc6e65ef36df9f694be5170d7db: timestamped SRT and caption burning.
- quality_gate.py 8960ebc06af8298536b2109c5d86b9a191de109f: FFmpeg decode, frame checks, SHA-256 packaging.
- publishing.py 5a9deef4776de9ef6b8930588345567591e83b87: package validation, dry run, private upload and attempt tracking.
- uploader.py 88da84e3320946c79726e5b273b83d042e33a96a: YouTube upload with retries.
- production_runner.py d1e954caea51970e168baf2879f2abc49afda2e9: gaming highlight orchestration; replace input stage with a scene-driven documentary pipeline.

Source: https://github.com/Binz2008-star/Robin-Content-Engine-v2/tree/main/src/robin_content_engine
Upstream test files for captioning, quality gate, publishing and uploader were observed, not run.

## Secondary candidates (README-level review)
- https://github.com/Binz2008-star/Ai-micro-publisher : topic discovery, quality review and cost tracking patterns; not a video renderer.
- https://github.com/Binz2008-star/local-llm-rig : local Ollama/qwen2.5:7b, measured on GTX 1060 6GB; script drafts only, independent source verification required.
- https://github.com/Binz2008-star/unified-llm-local : optional orchestration; defer.
- https://github.com/Binz2008-star/personal-ai-core : optional memory; defer.
- RAG engine: grounded retrieval patterns; do not transfer private data into this public repository.

## Missing capability
A text/storyboard-to-visuals engine. None of the inspected modules establishes cinematic generative video. Start with original/licensed still images and motion editing (FFmpeg); test a local image model against VRAM constraints; benchmark motion generation separately. No paid generation without approval. Do not promise a cinematic result until measured.

## Minimum next acceptance gate
Original or appropriately licensed assets, source ledger, English narration, 1080x1920, audio present, no decode errors, readable captions, human factual/rights approval, no automatic public upload. YouTube private upload only after approval; TikTok manual upload until a compliant integration is tested.
