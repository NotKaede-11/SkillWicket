# Improve routing from evidence

Use this when the user reports a missed or inappropriate route or asks to improve the skill system. Capture the task and the observed outcome. Keep task data local and record only the minimum needed to reproduce the routing issue.

1. Freeze a small answer key before making a change. Record expected routes and runners-up, one case reproducing the miss, nearby cases that must still work and a case that should skip the new route. A relevant route may contain multiple skills when each contributes a distinct phase.
2. Run the current router on the cases with the same available skill catalog. A read-only verifier compares decisions against the frozen answer key and gives specific reasons. Use a fresh evaluator for a substantial change when available. Keep random or subjective outcomes separate from deterministic checks.
3. Draft one candidate change beside the live instructions. The candidate author receives the miss and relevant context. Keep the answer key and verifier fixed. Compare both versions across the frozen cases, including cases the candidate author did not see when possible.
4. Record what improved, any regression, the tested versions and rollback. Promote a demonstrated improvement within requested skill-maintenance scope. Leave inconclusive or regressing candidates staged. Prefer one focused round and repeat only when the observed miss and task justify it.

Method adapted from the generator, verifier, coach, and promotion stages in [How To Build Self-Improving AI Agents with Claude](https://www.youtube.com/watch?v=UUg5oij7ptw). Skill evaluation happens during an authorized maintenance task. The routing entrypoint can recognize failures during ordinary work and use an appropriate fallback for that task.
