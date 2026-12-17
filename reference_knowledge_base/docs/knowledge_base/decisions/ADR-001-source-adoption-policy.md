# ADR-001: External source adoption policy

## Decision

External projects are evidence and design references, not automatic dependencies. Full source archives remain isolated. Only locally validated, license-compatible and interface-compatible components may enter the model core.

## Rationale

The four sources have different purposes and control semantics. Directly inheriting one architecture would mix AGC field permissions, idealized RL actions and literature-model assumptions.

## Promotion states

`watch` → `candidate` → `experimental` → `validated` → `default`.

## Rejection conditions

Reject or defer a candidate when its license is unclear, required variables are unobservable, units are incompatible, local validation fails, or it would override official AGC semantics.

