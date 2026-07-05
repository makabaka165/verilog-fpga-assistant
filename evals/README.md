# Evaluation Prompts

These examples are manual or agent-assisted evaluation fixtures for `verilog-fpga-assistant`. They do not depend on an online service or grader. Use them to compare answer quality before and after skill edits.

Recommended workflow:

1. Run the same prompt with the old and new skill text.
2. Save both outputs as raw artifacts.
3. Grade against `expected_behaviors`, `forbidden_behaviors`, and `grading_notes` in `evals.json`.
4. Prefer outputs that separate tool-backed evidence from AI-only reasoning, name residual risk, and avoid unsafe timing exceptions.

Primary scoring points:

- Hardware facts are collected before RTL, XDC, or timing fixes.
- The task branch and path type are classified before acting.
- The answer loads or cites the relevant bundled reference instead of generic advice.
- Tool evidence is distinguished from reasoning that has not been verified by Vivado/XSim.
- Residual risk and the next engineering check are explicit.
