# Engineering

Trace a representative input through its consumers and persistence boundary. Prefer an existing extension point over a parallel abstraction. Review dependency additions for maintenance cost and compatibility.

Keep contracts backward compatible where required. For a breaking change, identify affected consumers, migration order and the point where rollback becomes unsafe. Use an ADR for decisions with durable tradeoffs.

For parallel work, record file owners and shared interfaces first. Assign independent checks separately. The integrating owner reviews the combined diff and repeats boundary tests after integration.
