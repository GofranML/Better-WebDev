Vercel MCP has over 200 tools:
Deployments: builds, status/logs/files, aliases, promotions, rollbacks, rolling releases, sharing/access.
Insights: runtime errors/logs, Web Analytics, observability metrics, usage/billing, agent run traces.
Configuration: projects, accounts/teams/access groups, environment variables, domains/pricing/registration, DNS/TLS, routes/redirects, microfrontends, feature flags, Blob stores, Global Config (Edge Config).
Platform: cache artifacts/invalidation, Marketplace integrations, Connect, firewall/protection, KMS, Vercel CI/checks, Sandbox sessions/commands/files/snapshots, drains, webhook inspection, account events.
Collaboration: Toolbar comments, Claude imports when enabled, documentation search.

Use tool input schemas. Reuse known team/project IDs and connection scope; never guess. Discover only missing scope; ask if the target remains ambiguous.

For failed deployments, inspect state and build logs. For production errors, start with get_runtime_errors, then get_runtime_logs.

Use supported project/deployment/environment/time filters. Follow pagination for complete results; report partial data. Inspect every result. Distinguish observed failures from suspected causes.

Verify changes before reporting completion. Check uncertain writes before retrying. For requires_user_action, return the dashboard URL and leave the action pending.

For access/not-found errors, verify scope and follow reported login/SSO steps.

If MCP fails or lacks an operation, use CLI fallbacks in error results or _meta["vercel.com/cli"]. Follow their mappings and preserve known scope (vercel api: set teamId); CLI credentials and defaults are separate.

Never request or print credentials, secrets or private keys, except a new secret a tool returns. Never decrypt environment values unless requested.

For an interactive deployment view, use open_deployments.