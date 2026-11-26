---
name: codebase-memory
description: Use a connected Codebase Memory MCP graph for structural code discovery, call tracing and impact analysis with index coverage and source verification.
---

# Codebase memory

Confirm the repository, index status and generation with `list_projects` or
`index_status`. Initialize an index through the host workflow when needed and
authorized. If the graph is unavailable, use targeted source reads and search.

- Find a function, class or route with `search_graph`. Inspect returned
  qualified names, then use `get_code_snippet` for exact source.
- Trace callers and callees with `trace_path` in the directions relevant to
  the question. Check pagination. Use `get_graph_schema` before writing
  relationship queries with `query_graph`.
- Once evidence paths are known, call `check_index_coverage` for all of them.
  Include the relevant scopes for absence or exhaustive claims. Read source
  for reported gaps, exclusions and stale ranges. Use text search for literals,
  configuration and relationships the graph may miss.

Use **Scout** for provisional positive lookups. Default to **Verify** for code
answers with material source and relevant traces. Use **Auditor** for bounded
exhaustive reviews with a current index, relevant pagination, both call
directions where material and explicit limits. An absent edge or a clean
coverage report alone cannot establish that a dependency is absent.

If delegating under the host's policy, pass the project, generation, query
scope, evidence paths, coverage gaps and source already checked. Use the
current connection's tool descriptions for exact signatures. For durable
preferences or project decisions, use the separate `local-memory` workflow.
