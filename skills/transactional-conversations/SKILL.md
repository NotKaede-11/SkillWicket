---
name: transactional-conversations
description: Build or debug conversational workflows that commit orders or other business transactions. Use for explicit state transitions, confirmation guards, inventory consistency and live dispatch contracts.
---

# Transactional conversations

Let the model propose an intent; let deterministic application code authorize
and execute it. Establish the state-transition table, allowed operations and
commit boundary from the current product contract.

An ordering workflow can use greeting, ordering, review and confirmed states,
with review returning to ordering for edits. Choose state names and transitions
from the application's actual contract.

## Enforce the business boundary

Validate session ownership, current state, item identity, quantity, availability
and prices server-side for every mutation. Reject illegal transitions and edits
to locked sessions even through direct API calls or stale browser tabs.

At confirmation, recheck stock and atomically deduct inventory, persist the
order and lock the session. Make repeat confirmation idempotent. Concurrent
sessions must not oversell stock. Domain calculations belong to deterministic
code; read tax settings, inclusion rules, currency and rounding from the current
product contract.

## Keep consumers on one contract

Inspect a real serialized cart/ticket, its documented schema and both consuming
views. Normalize legacy aliases at a named boundary with an explicit migration
scope. A missing required total is an error to diagnose; substituting zero or
an empty items array can conceal lost data. Use nullish handling where zero is
valid, validate finite amounts and keep quantity/unit-price/line-total semantics
consistent across API, receipt and dispatch views.

## Dispatch after commit

Publish changes from committed state. Keep customer confirmation state separate
from the kitchen/fulfillment lifecycle. When realtime delivery is used, define
reconnect reconciliation against authoritative state; a broadcast is not durable
delivery by itself. Use an outbox only when the required delivery guarantees
justify it.

For local-only operation, verify speech, fonts, model assets and fallback paths
without internet. A rule parser supports a bounded intent set and should ask for
clarification outside it; it does not inherit general model understanding.

Verify sold-out requests, excess quantity, skipped review, repeated confirmation,
concurrent stock claims, post-confirm edits through UI and API, receipt totals,
dispatch contents and reconnect recovery. Use a synthetic database and leave
real orders untouched unless their mutation is explicitly authorized.
