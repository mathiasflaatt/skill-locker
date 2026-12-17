# Laziness Protocol

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Reuse before writing.** Prefer an existing helper in the codebase, then the standard library or an installed dependency, before writing new code.
- **Minimize the diff.** Make the smallest change that solves the problem. Skip speculative wrappers, options, config, and "for later" abstractions. Fewer lines beat "elegant" boilerplate.
