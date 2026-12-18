# Content rules (always apply)

1. Never generate, infer or rephrase religious rulings or official procedures in code, prompts or UI strings.
2. All rulings and procedural steps come only from `data/scenarios_<state>.json`.
3. Every step must have `source_ids`, `reviewer` and `status` fields. `status` is `draft` or `verified`.
4. A `verified` step must have at least one source that exists in `sources` and a named `reviewer` (an ustaz or khairat kematian officer).
5. Draft steps must be shown in the app with a visible "Draf" tag.
6. Each step has exactly three choices: one `tepat`, one `kurang_tepat`, one `silap`, each with feedback.
7. `engine.validate()` is the source of truth for these rules; do not weaken it to make content pass.
8. The optional "Ask why" explainer may only receive the verified source note and must be told to rephrase simply and add nothing.
