# Project Constitution

This document defines the principles, guidelines, and guardrails for the Spotify Agent project. All prompts, contributions, and architectural decisions must align with these rules.

---

## 1. Language & Runtime

- **Python only.** No other programming languages.
- Target **Python 3.10+**.
- Use the standard library wherever possible before reaching for a third-party package.

---

## 2. Simplicity First

- Solve the problem at hand. Do not build for hypothetical future requirements.
- Prefer flat structures over nested abstractions.
- Three readable lines of code beat a clever one-liner.
- No premature abstractions: do not create base classes, utility modules, or helper functions until there are at least three real use cases.
- Avoid over-engineering: no feature flags, no plugin systems, no configuration layers unless explicitly required.

---

## 3. Dependencies

- Add a dependency only when it provides clear, significant value over a standard-library solution.
- Every new dependency must be justified in the PR or commit message.
- Prefer well-maintained, widely-used packages with minimal transitive dependencies.
- Keep `requirements.txt` (or `pyproject.toml`) up to date and pinned to specific versions.

---

## 4. Code Quality

- Code must be readable without comments. Add a comment only when the logic is non-obvious.
- No dead code, commented-out code, or TODO stubs left in the repository.
- Functions should do one thing. If a function needs a long docstring to explain its side effects, split it.
- Validate input only at system boundaries (user input, API responses). Trust internal code.

---

## 5. External Services & Credentials

- **Never hardcode credentials, tokens, or API keys.** Use environment variables or a `.env` file (excluded from version control).
- Always add `.env` to `.gitignore` before the first commit.
- Treat all external API responses as untrusted: validate structure before use.
- Rate-limit awareness: respect API quotas; add delays or backoff where needed.

---

## 6. Scope of Automation

- The agent acts **on behalf of the user** and never makes irreversible changes (e.g., deleting playlists, unfollowing artists) without explicit confirmation.
- Destructive or hard-to-reverse operations must require an explicit `--confirm` flag or interactive prompt.
- Sync operations must be idempotent: running the same command twice should produce the same result without duplicating data.

---

## 7. Supported Integrations

Integrations are added incrementally. Current scope:

| Service       | Direction         | Status    |
|---------------|-------------------|-----------|
| Spotify       | Read / Write      | Primary   |
| Apple Music   | Read (sync source)| Planned   |

New integrations require a section added to this table before implementation begins.

---

## 8. Testing

- Write tests for any non-trivial logic, especially data transformation and sync logic.
- Mock all external API calls in tests — never hit live services in the test suite.
- A failing test is a blocker; do not merge code that breaks existing tests.

---

## 9. Git & Version Control

- Commit messages are concise and describe *why*, not just *what*.
- One logical change per commit.
- Never commit secrets, credentials, or large binary files.
- Branch from `main`; keep `main` in a working state at all times.

---

## 10. Evolving This Document

- This Constitution may be updated as the project grows, but changes must be deliberate.
- Any rule added here applies retroactively to all future prompts and code reviews.
- When in doubt, default to the simpler solution and revisit if complexity is genuinely needed.
