---
name: local-ai-pipelines
description: Build or repair local LLM generation pipelines with runtime schemas, bounded repair, resource-aware queues and durable stage recovery. Use for structured generation and local inference reliability, rather than general model advice.
---

# Local AI pipelines

Separate service availability, generation, validation, job control and
persistence. Inspect the actual provider/client API and installed versions
before changing calls. Keep local-only requirements explicit; a fallback may
change latency or capabilities, but must preserve the user's data boundary.

## Validate before accepting

Define runtime schemas for required fields, ranges, references and domain
constraints. Request structured output when supported, then validate it:
syntactically valid JSON is not proof of a correct syllabus or factual answer.

On validation failure, return concise field paths, offending values and allowed
alternatives to the repair step. Bound attempts, per-call timeouts and total job
time; retain the last useful diagnostic and finish in a visible failure state
when exhausted. Save only validated stage outputs as completed checkpoints.

For curriculum tasks, load
[references/curriculum-contracts.md](references/curriculum-contracts.md). Its
schedule constraints are configurable inputs rather than universal rules.

## Bound execution

- Probe daemon reachability and model availability with an actual configured
  connection timeout. A `try/except` around generation does not set a timeout.
- Measure elapsed work with a monotonic timer. Separate queue wait, model load,
  generation and validation time. Obtain model identity from configuration or
  manifests rather than asking the model to describe itself.
- Start with one active inference job when measured memory constraints warrant
  it. Keep submission/progress responsive; use a worker or client compatible
  with the server's event loop. A process-local queue serializes only that process;
  multiple workers require shared admission control or one inference owner.
- Bound queue size. Catch per-job failures, persist failed/cancelled status and
  release queue accounting in `finally` so a failed job cannot strand later work.

## Recover at validated boundaries

Persist the job ID, schema/prompt version, input/model identities, completed
stages and outputs. Write checkpoints through a temporary file and atomic
replacement where supported. Resume at the earliest incomplete stage only when
its dependencies still match; mark incompatible checkpoints for review.

Keep cancellation explicit. Do not label partial tokens as a completed stage.
Use a deterministic fallback only for intents it actually handles; report its
use and fail clearly outside that scope. Offline STT/TTS requires a verified
local backend and installed assets, not merely a library with those capabilities.

Verify invalid JSON, repeated validation failure, unavailable daemon/model,
multiple submissions, worker exception, cancellation and restart recovery using
synthetic jobs. Separate mocked orchestration tests from live model tests; report
only measured latency or success rates.
