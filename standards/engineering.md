# Engineering

Trace a representative input through its consumers and persistence boundary. Prefer an existing extension point over a parallel abstraction. Review dependency additions for maintenance cost and compatibility.

Keep contracts backward compatible where required. For a breaking change, identify affected consumers, migration order and the point where rollback becomes unsafe. Use an ADR for decisions with durable tradeoffs.

For parallel work, record file owners and shared interfaces first. Assign independent checks separately. The integrating owner reviews the combined diff and repeats boundary tests after integration.

## Delegated delivery

Use only authorized roles needed for the change. Keep a small vertical slice with caf_engineering or split by file ownership. The parent records the contract and resolves conflicts before writing.

- caf_architect reviews compatibility. caf_design describes the interaction and accessibility criteria.
- caf_frontend owns client behavior and API consumption. caf_backend owns service rules, authorization and wire contracts. caf_database owns schema, constraints, indexes and migration artifacts. Assign shared types and generated files to one owner.
- Each owner returns changed paths, contract changes, tests with observed results, gaps and requests to other owners. The parent integrates or assigns separate integration files to caf_engineering.
- caf_security reviews access controls and tenant isolation. caf_devops reviews rollout and recovery. caf_qa independently verifies the integrated journey. Layer results alone cannot prove feature completion.
