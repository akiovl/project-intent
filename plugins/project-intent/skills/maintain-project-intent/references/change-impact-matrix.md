# Change impact matrix

Use this matrix when a request's intent blast radius is unclear.

| Change | Intent areas to inspect | Common secondary areas |
| --- | --- | --- |
| Add or remove an externally visible surface, command, endpoint, package, document type, report, dataset, or operator workflow | Capability map, specific behavior page, relationship map | Navigation, API/reference docs, release docs, examples, tests |
| Change an action, input, output, save/commit point, default, error, permission, or recovery path | Specific contract and linked guarantees | Help text, schemas, validation, tests, runbooks |
| Rename a user- or stakeholder-facing concept | Language, every affected contract, coverage and relationships | Code symbols where useful, docs, examples, analytics labels |
| Change access, privacy, safety, trust, retention, or destructive behavior | Foundation, standing decisions, affected contracts | Security docs, policies, migrations, support and operations |
| Change timing, ordering, lifecycle, background work, or delivery | Specific contract and system/operational guarantees | Schedulers, queues, notifications, runbooks, tests |
| Change project purpose, audience, scope, supported use, or non-goal | Project promise, boundaries, language, standing decisions | README, roadmap, positioning, contribution guidance |
| Split, merge, or reorganize implementation only | Read relevant intent; normally no intent edit | Architecture maps, source-reading tests, contributor docs |
| Fix implementation that contradicts intent | Keep intent stable unless it was unclear | Code, tests, secondary docs, migration/cleanup notes |
| Change a protected rule | Standing decision and every dependent contract | Tests that lock the rule, contributor instructions |

## Questions to answer

Before calling an edit meaning-neutral, ask:

1. Could a stakeholder observe a different result?
2. Does the project accept, reject, store, publish, schedule, deliver, or delete something differently?
3. Did a default, boundary, term, permission, error, recovery path, or guarantee change?
4. Did coverage gain or lose a current entry?
5. Would an informed owner describe the project differently after this change?
6. Would the entrypoint or capability map now route a cold-start reader incorrectly?

Any “yes” usually requires an intent update. Pure implementation substitutions with identical observable meaning do not.
