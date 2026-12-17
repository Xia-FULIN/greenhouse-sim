# Architecture and model composition

The preferred local architecture has separate layers for control intent, hidden-controller surrogate, actuator dynamics, coupling/effect models, central conservation equations and delayed observations.

Greenhouses-Library is the primary structural reference for independently connected components and typed physical flows. GreenLight is the primary reference for model composition and literature-linked definitions. Gym2 contributes environment orchestration patterns; GreenLightPlus contributes external-tool integration patterns.

Local requirement: no external architecture may bypass the AGC authority layer or directly mutate the central climate state.

