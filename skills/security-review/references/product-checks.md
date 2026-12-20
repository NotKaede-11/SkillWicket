# Product security acceptance checks

Use a disposable test database, two synthetic users, a separate administrator and mock external services. Choose the relevant boundaries. For each, exercise an allowed path, a denied path and the resulting persistent state. Prefer native integration tests. Avoid live payment providers, real user data and production probes. Report anything untested.

| Boundary | Expected behavior and regression evidence |
|---|---|
| Admin navigation | Anonymous and ordinary accounts cannot read or mutate privileged data via the page or its underlying API. Verify server enforcement regardless of menu visibility. |
| Object ownership | A second tenant cannot access another user's object by identifier. Check reads, changes, exports and storage paths. Test database row policies with actual application roles where supported. |
| Browser secrets | Inspect synthetic production bundles, maps, logs and environment exposure. Keep privileged keys server-side. Separate intentionally publishable identifiers. |
| Price authority | Resolve SKU, discounts, currency, tax and totals on the server. Ignore or reject inconsistent client totals. Assert the stored charge matches the trusted quote. |
| Quantities | Reject invalid types, negative, zero, fractional or excessive counts according to product rules. Check inventory and totals remain consistent. |
| Payments | Verify provider signatures on the original payload, event age where supported, account, order, currency, amount and final provider status. A browser redirect alone cannot mark an order paid. |
| Replay and races | Use transactions, uniqueness constraints and idempotency keys. Concurrent redemption and repeated or out-of-order webhook fixtures must grant the entitlement at most once. |
| Registration | Allowlist writable fields. Assign roles server-side. Require verified email ownership before granting email-dependent privileges. Test role transitions and recovery separately. |
| Authentication | Use a maintained password hashing library with a modern adaptive hash. Check one-time code expiry, single use and bounded attempts per identity and source. Avoid logging codes or tokens. |
| AI integrations | Treat retrieved text, files and model outputs as untrusted data. Enforce permissions outside the model. Mock tools and assert that instructions embedded in test documents cannot trigger unrelated writes or reveal a synthetic secret. |
| Stored content | Render untrusted strings as text, use contextual escaping and sanitize intentionally supported rich markup. Test all views including administrative and export surfaces. |
| Uploads | Verify actual file format and decoding, size, dimensions and ownership. Generate safe names and store outside executable paths. Reject unsupported files before persistence. |
| Operations | Exclude local environment files, review tracked history and build artifacts, disable production debug views and redact sensitive logs. Rotate exposed secrets through an authorized process. Review dependency advisories and retest updates. |
| Database access | Bind values through the driver, allowlist dynamic identifiers and use least privilege. Where supported enable and test row-level security for tenant data, including denial when identity is absent. |
| Sessions and origins | Favor secure HttpOnly cookies where appropriate, with SameSite and CSRF protections. Keep long-lived credentials out of browser storage. Limit credentialed CORS to approved origins and authorize requests independently. |
| Form and API validation | Validate schemas, size limits, types and allowed state transitions on the server. Test direct requests with missing fields. Apply endpoint-specific rate limits and bounded retries. |

Record the boundary, test, expected state, observed state, evidence and remaining uncertainty. Use [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) for deeper coverage and the [payment integration checklist](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.html) for payment systems. For AI-assisted diff review, require a reachable data path, filter speculative findings and preserve human review. Evaluate permissions and data handling before enabling any external reviewer such as [Claude Code Security Review](https://github.com/anthropics/claude-code-security-review).
