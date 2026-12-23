# Humanoid-Robot-Intelligence

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![MIT License](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT) [![LICENSE](https://img.shields.io/badge/license-Anti%20996-blue.svg)](https://github.com/996icu/996.ICU/blob/master/LICENSE)

> [!IMPORTANT]
> **Updates to this repository are paused.** Visit [eaipapers.club](https://eaipapers.club/) for daily updates. The site automatically collects and lists new papers published each day.

Humanoid would be the best embodiment of Artificial Super Intelligence.

## Paper index

Browse by research contribution. Start with [Surveys](evaluation/surveys.md) for an overview or [Benchmarks](evaluation/benchmarks.md) for evaluation tasks and metrics. A paper may appear in more than one topic when it contributes to both.

### Data and motion processing

- [Datasets](data/datasets.md)
- [Training Data Generation](data/data-generation.md)
- [Human Motion Recovery](data/motion-recovery.md)
- [Motion Editing](data/motion-editing.md)
- [Applications of Motion Editing](data/applications-of-motion-editing.md)
- [Motion Retargeting](data/motion-retargeting.md)
- [Impact of Data](data/impact-of-data.md)

### Models

These papers study the representations and predictive models that robots learn and reuse across tasks.

- [Behavior Foundation Models](models/behavior-foundation-models.md)
- [Vision-Language-Action Models](models/vision-language-action.md)
- [World Models](models/world-models.md)
- [World-Action Models](models/world-action-models.md)
- [Generalist](models/generalist.md)

### Policies

These papers study how robots use goals, observations and demonstrations to choose actions or generate motion sequences.

- [Autonomous Policy](policies/autonomous-policy.md)
- [Motion Generation](policies/motion-generation.md)
- [Whole-Body Intelligence](policies/whole-body-intelligence.md)

### Control

These papers study how robots execute commands, track reference motions and coordinate their bodies over time.

- [Motion Tracking](control/motion-tracking.md)
- [Whole-Body Control](control/whole-body-control.md)
- [Teleoperation](control/teleoperation.md)
- [Long-Horizon Control](control/long-horizon-control.md)

### Robot skills

- [Perception and State Estimation](skills/perception.md)
- [Navigation](skills/navigation.md)
- [Locomotion](skills/locomotion.md)
- [Running](skills/running.md)
- [Standing Up and Fall Recovery](skills/stand-up.md)
- [Reactive Safety](skills/reactive-safety.md)
- [Manipulation](skills/manipulation.md)
- [Loco-Manipulation](skills/loco-manipulation.md)
- [Humanoid Scene Interaction](skills/humanoid-scene-interaction.md)

### Tasks

- [Multi-Agent Interaction](tasks/multi-agent-interaction.md)
- [Sports Games](tasks/sports-games.md)

### Transfer

- [Sim-to-Real](transfer/sim-to-real.md)
- [Real-to-Sim-to-Real](transfer/real-to-sim-to-real.md)
- [Cross-Embodiment Transfer](transfer/cross-embodiment-transfer.md)

### Embodiment

- [Body and Control Co-Design](embodiment/body-control-co-design.md)

### Evaluation and reviews

- [Benchmarks](evaluation/benchmarks.md)
- [Surveys](evaluation/surveys.md)

## Browse by architecture

This second index groups selected papers by the role a component plays and how the system connects its components. S0, S1 and S2 are functional labels used here. Individual papers may use different names or combine roles.

- [System 0 — Reactive Control](architectures/system-0.md)
- [System 1 — Action Generation](architectures/system-1.md)
- [System 2 — Task Reasoning and Planning](architectures/system-2.md)
- [Hierarchical Architectures](architectures/hierarchical-architecture.md)
- [End-to-End Architectures](architectures/end-to-end-architecture.md)

In [TWIST2](https://arxiv.org/html/2511.02832v1), a visual policy generates motion commands during autonomous operation (S1). During teleoperation a person supplies those commands. The same controller tracks them in both modes (S0).

In [multi-step humanoid manipulation](https://arxiv.org/abs/2506.22827), a vision-language planner selects a skill and monitors completion (S2). The skill policy produces whole-body targets (S1), and a feedback controller tracks them (S0).

[FRAMES](https://arxiv.org/abs/2609.22538) shows how S2 responds when execution goes wrong. A planner selects a subtask, and a monitor checks the result using camera views and robot feedback. If the skill fails, the monitor stops it and sends evidence back to the planner.

[GR00T N1](https://arxiv.org/abs/2503.14734) illustrates how the two views overlap. Its vision-language and action modules have distinct roles within a jointly trained model.

## Maintaining the collection

See [AGENTS.md](AGENTS.md) for topic boundaries, source verification and local checks. The [catalog review](docs/catalog-review.md) records the scope and exceptions of the December 2026 audit.

## Star History

[![Star History](https://api.star-history.com/svg?repos=Evan-wyl/humanoid-robot-intelligence&type=Date)](https://star-history.com/#Evan-wyl/humanoid-robot-intelligence&Date)
