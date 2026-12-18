# Requirements: scenario engine

1. **Load scenarios.** WHEN the app starts THE SYSTEM SHALL load `data/scenarios_selangor.json` and show the three scenarios A, B and C.
2. **Show a step.** WHEN a scenario starts THE SYSTEM SHALL show the intro, the step number out of the total, the question and three choices in a stable shuffled order.
3. **Score a choice.** WHEN the player picks a choice THE SYSTEM SHALL score it (tepat 2, kurang_tepat 1, silap 0) and never end the run.
4. **Show feedback.** AFTER every choice THE SYSTEM SHALL show the result label, the consequence, the correct step, the source tag(s) and a "Draf" tag for unverified steps.
5. **Readiness.** WHEN a scenario ends THE SYSTEM SHALL show Tahap Kesediaan: Bersedia (80%+), Hampir Bersedia (50-79%) or Perlu Belajar Lagi (<50%).
6. **Checklist.** WHEN a scenario ends THE SYSTEM SHALL show the ordered checklist and let the player download it as text.
7. **Compare.** THE SYSTEM SHALL show a side-by-side comparison of the three paths.
8. **Sources.** THE SYSTEM SHALL list every source with the steps that use it and the count of verified steps.
9. **Readiness check.** THE SYSTEM SHALL offer an optional 5-question check before and after play and show both scores.
10. **Content rules.** THE SYSTEM SHALL reject (fail tests for) any verified step without a known source or a reviewer.
11. **Access.** THE SYSTEM SHALL work on a phone with no login and store no personal data.
