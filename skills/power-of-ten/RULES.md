# The ten rules in Python

Each rule keeps its purpose and drops its C wording. "Look for" needs reading; Ruff finds only the codes listed.

| # | Original rule | Look for in Python | Ruff |
|---|---|---|---|
| 1 | Simple control flow, no recursion | Recursion whose depth depends on input; branching too tangled to test | `C901` |
| 2 | Every loop has a fixed upper bound | Retry, polling, pagination and agent loops without a cap; network, subprocess, lock or queue waits without a timeout; blocking calls inside `async def` | `S113`, `ASYNC` |
| 3 | No dynamic allocation after initialisation | Caches, queues and lists that grow for the life of the process; whole files, uploads or result sets read into memory; fan-out sized by input | `B019` |
| 4 | Functions fit on one page (about 60 lines) | Long functions that mix decisions with side effects, so neither can be tested alone | `PLR0915` |
| 5 | At least two assertions per function | Invariants unchecked where state changes or results are reported. Judge by place, never by count | `S101` |
| 6 | Smallest possible scope | Mutable globals, lazy singletons shared across threads, mutable defaults | `PLW0603`, `B006`, `B023` |
| 7 | Check return values and parameters | Swallowed exceptions; failures turned into empty or default values the caller treats as real; partial success reported as success; unvalidated input at a boundary, including LLM output | `BLE001`, `E722`, `S110`, `S112`, `B904`, `B905`, `PLW1510`, `RUF006` |
| 8 | Limited preprocessor | `eval`, `exec`, import-time side effects, monkeypatching, flag combinations nobody tests | `S102`, `S307` |
| 9 | Restricted pointers | Dynamic dispatch (`getattr` by string, registries, callbacks) that hides which code runs on a critical path | none |
| 10 | All warnings on, zero warnings, checked daily | No linter or type checker, or not enforced in CI; blanket ignores | `PGH003`, `PGH004`, `RUF100` |

Rule 5: production checks raise an explicit exception, because `python -O` strips `assert`. `S101` therefore flags asserts in production code; ignore it in tests.

## Scan command

`--isolated` ignores the repo's config, so results are comparable between repos. Suppressions (`# noqa`) still apply: read them.

```sh
ruff check --isolated --no-cache --output-format concise \
  --select C901,S113,ASYNC,B019,PLR0915,S101,PLW0603,B006,B023,BLE001,E722,S110,S112,B904,B905,PLW1510,RUF006,S102,S307,PGH003,PGH004,RUF100 .
```

Every hit is a candidate, not a finding.
