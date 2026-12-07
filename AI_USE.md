# AI Tool Usage Log

| Date | AI Tool Used | Purpose / Context | Key Outcome |
| :--- | :--- | :--- | :--- |
| Oct 26, 2026 | Gemini | Draft specification, testable requirements, and Given/When/Then acceptance criteria. | Produced initial SPEC.md, README.md proposal, and AI_USE.md structure. |
| Oct 26, 2026 | Gemini | Critique specification draft for edge cases and testability. | Added explicit minimum point validation requirement (R5). |
| Nov 15, 2026 | Gemini | Generate `pytest` test scripts under `tests/` for acceptance criteria R1–R5. | Created automated unit tests and verified assertions locally against `SPEC.md`. |
| Nov 15, 2026 | Gemini | Structure `TESTING.md` report, validation error margins, and bug log. | Documented test results, $\pm 2.5\text{ dBm}$ error margin, and bug fixes. || Dec 7, 2026 | Claude (Opus 5.5) | Review the repository after grading feedback; complete SPEC.md, harden R5 validation, refactor the heatmap code for testing, rewrite tests, measure accuracy, update TESTING.md and README. | 19 passing tests that exercise the code, measured interpolation error, completed documentation; work merged into `main`. |
