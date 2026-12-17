# Architecture and model composition

The preferred local architecture has separate layers for control intent, hidden-controller surrogate, actuator dynamics, coupling/effect models, central conservation equations and delayed observations.

Greenhouses-Library is the primary structural reference for independently connected components and typed physical flows. GreenLight is the primary reference for model composition and literature-linked definitions. Gym2 contributes environment orchestration patterns; GreenLightPlus contributes external-tool integration patterns.

Local requirement: no external architecture may bypass the AGC authority layer or directly mutate the central climate state.

Candidate-closure policy: a `require_candidate_closure` run must declare a non-empty required-flux-domain set and cover it completely. Component manifests that declare ownership for the components they contain but omit the required-domain list are not evidence that the intended greenhouse network is complete; reject before advancing the first substep.

