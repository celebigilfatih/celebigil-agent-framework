---
name: caf-feature
description: "Deliver a new user-visible capability or API behavior across the required layers. Use for new functionality with observable acceptance criteria."
---

# Deliver a feature

Express the main outcome and a rejected or empty input as observable examples. Locate the closest working flow, its public contract and existing tests. Identify data, access and compatibility impacts before extending it.

Implement the smallest complete path from input to observable result. Reuse validation and permission checks at the authoritative layer. Handle failure without losing user state. Keep unrelated refactors separate.

Exercise the examples and one existing consumer. For schema changes document compatibility and recovery before execution. Return changed paths, checks with outcomes, any rollout prerequisites and remaining gaps.
