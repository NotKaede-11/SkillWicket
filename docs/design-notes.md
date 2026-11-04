# Design notes

Skills express reusable decisions and verification criteria. Examples are
generic and carry no implication about a particular application or its author.

| Concern | Guidance |
| --- | --- |
| Mutation replay | Count business effects only from newly accepted operations, including concurrent retries |
| Filesystem containment | Check path components and physical ancestors; string prefixes alone are insufficient |
| Calendar grouping | Distinguish stored instants from dates in the configured timezone |
| Runtime safety | Exercise the failing execution path alongside static checks |
| API contracts | Normalize documented compatibility fields at a maintained boundary and detect missing required values |
| Inference timeout | Configure actual timeouts rather than inferring them from observed failures |
| Job queues | Release accounting after errors and distinguish process-local from shared admission control |
| Offline support | Verify installed backends and assets rather than assuming library capabilities |
| CPU downloads | Treat browser platform information as a hint and expose explicit requirements |
| Experiment conclusions | Keep observations, user decisions, statistical outcomes and release acceptance distinct |

Use existing project contracts for tax settings, typography, provider choices,
schedules and other product-specific decisions. Keep changing operational facts
in the relevant workspace rather than embedding them in reusable skills.
