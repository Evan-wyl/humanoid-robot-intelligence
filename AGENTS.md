# Maintaining Humanoid Robot Intelligence

This repository is an English Markdown bibliography. The topic files are the source of truth. GitHub renders them directly. No package installation or site build is needed.

## Adding or revising a paper

1. Open the source. Compare the title, authors and abstract to the intended work. Check version history if the title changed. Never replace a suspicious title with the target page's text until the work's identity is clear.
2. Prefer the current unversioned `https://arxiv.org/abs/YYMM.NNNNN` page. Otherwise use a stable proceedings, DOI, OpenReview or author page. If the paper is unavailable, identify a project or model card explicitly as a fallback in the review notes. Record unresolved checks rather than guessing.
3. Copy the source title, preserving capitalization and punctuation. Collapse line breaks and use readable Unicode for mathematical names. Use the first arXiv submission year, or the cited publication year for other sources. A later revision does not change the arXiv year.
4. Search by bare identifier and title across all topics. Treat arXiv version suffixes and PDF links as aliases. Two different IDs with the same title require an author and abstract check. A thesis and a paper may share a name.
5. Read the abstract and identify the main result. Check the method and experiments when ambiguous. Place the work in the most specific topic. Cross-list only for a distinct contribution that readers would seek independently, using the identical line everywhere. A demonstration on a task alone does not justify another entry.

## Topic boundaries

Use the nine primary directories below in README order. Read the scope notes in the candidate files before deciding where to add a paper.

| Directory | Main contribution |
| --- | --- |
| `data/` | Datasets, synthetic training examples, data quality and scaling, human motion recovery, editing or retargeting. |
| `models/` | Reusable behavior models, vision-language-action models, predictive world models, world-action models and generalist systems. |
| `policies/` | Learning what actions or motion sequences to choose from goals, observations or demonstrations. |
| `control/` | Executing commands, tracking reference motions, coordinating joints, teleoperation and sustained control over long sequences. |
| `skills/` | A capability such as locomotion, manipulation, navigation, perception, scene interaction or recovery. |
| `tasks/` | A specific game, sport or multi-agent interaction whose rules or coordination requirements shape the method. |
| `transfer/` | Deployment across simulation and hardware or transfer of policies and representations across embodiments. |
| `embodiment/` | Physical design and its interaction with control, including joint optimization of morphology and behavior. |
| `evaluation/` | Benchmarks, evaluation protocols and surveys. |

When multiple directories seem relevant, identify what the paper produces.

- For a reusable representation or predictor, use `models/`. For goal-driven action selection, see [Autonomous Policy](policies/autonomous-policy.md). For learning whole-body behaviors from human experience, see [Whole-Body Intelligence](policies/whole-body-intelligence.md). A learned controller whose main contribution is reliable execution belongs in `control/`.
- Synthetic training examples belong in [Training Data Generation](data/data-generation.md). A desired trajectory belongs in [Motion Generation](policies/motion-generation.md). A policy that follows it belongs in [Motion Tracking](control/motion-tracking.md).
- Mapping a reference to a new body belongs in [Motion Retargeting](data/motion-retargeting.md). Reusing learned behavior on another robot belongs in [Cross-Embodiment Transfer](transfer/cross-embodiment-transfer.md).
- Use [World Models](models/world-models.md) for predicting outcomes and [World-Action Models](models/world-action-models.md) for coupling predictions with action generation.
- Use [Whole-Body Control](control/whole-body-control.md) for general coordination methods and [Loco-Manipulation](skills/loco-manipulation.md) for the specific ability to handle objects while moving.
- Use [Datasets](data/datasets.md) for released corpora and [Benchmarks](evaluation/benchmarks.md) for standardized evaluations.

## Architecture index

The [architecture index](README.md#browse-by-architecture) is a second view of selected papers. Keep each work in a primary topic and copy its exact paper line into the relevant files under `architectures/`. The checker verifies both primary coverage and consistent metadata.

Classify by the inputs, outputs and role of a component described in the abstract or method. The S0–S2 labels are editorial. Only attribute a label to the authors when the paper uses it. A model name or training stage alone is insufficient evidence.

- [S0](architectures/system-0.md) executes motion targets through feedback control. Check both [Motion Tracking](control/motion-tracking.md) and [Teleoperation](control/teleoperation.md) for generalist trackers and real-time controllers. The reference can come from a person, a recording or an autonomous policy. Look for a controller that uses robot state to execute commands. Capture, retargeting, communication and data collection alone do not qualify.
- [S1](architectures/system-1.md) generates actions or short motion targets from observations and goals. Check the deployed policy for action chunks, motion tokens, local trajectories, footsteps or force commands. A model that only predicts future observations or a tracker that only follows supplied references is insufficient. Cross-list with S0 when the paper documents both command generation and feedback control.
- [S2](architectures/system-2.md) interprets instructions, plans tasks, selects skills or checks completion. Look for a decision that guides execution, such as choosing a subgoal, routing to a skill, selecting a strategy or revising a plan after failure. Include an explicitly documented S2 reasoning or grounding module. Language input, memory, future prediction or long execution time alone does not establish an S2 role.
- [Hierarchical architectures](architectures/hierarchical-architecture.md) describe distinct runtime roles and the interfaces between them.
- [End-to-end architectures](architectures/end-to-end-architecture.md) learn a direct input-to-action mapping within a specified task. Check the scope of that mapping before classifying the whole system.

A paper can appear under multiple roles when each is documented. A jointly trained system can also have distinct runtime modules. Keep examples in the README aligned with the indexed papers.

## File format

Use lowercase kebab-case paths. Give each topic a level-two heading, a short scope note beginning with `> `, and descending level-three year headings. Use one or two English sentences to describe the research question and types of contributions collected here. Link to nearby topics when the distinction helps readers.

Insert new entries at the top of the matching year. Keep one blank line between blocks and a final newline.

```markdown
## Benchmarks

> These papers introduce evaluation environments, tasks, protocols and metrics for comparing humanoid systems.

### 2026

[2026] [HumanoidArena: Benchmarking Egocentric Hierarchical Whole-body Learning](https://arxiv.org/abs/2606.17833)
```

## Directory changes

Keep each active list directly inside its topic directory. Add exactly one README bullet under the corresponding section, using the topic heading as the label and its repository-relative path as the target.

Keep only `README.md` and `AGENTS.md` as Markdown files at the repository root. When moving or merging topics, link the README and scope notes directly to the new files. Verify that every paper is accounted for and no internal links use the old paths. Remove obsolete topic files and empty topic directories without leaving forwarding pages.

For a directory change, update `TOPIC_DIRS` in the checker if needed. Compare the paper lines before and after a move, including order and intentional cross-listings. Finish by updating this guide to reflect the final layout and rerunning verification.

Keep maintenance notes under `docs/` and utilities under `scripts/`. Avoid unrelated reordering.

## Verification

Run from the repository root with Python 3.9 or later.

```sh
python3 scripts/check_catalog.py
git diff --check
```

The offline check covers topic scope notes, entry structure, years, duplicate URLs, cross-list consistency, local Markdown links and index coverage. For a full current-title refresh, run `python3 scripts/check_catalog.py --arxiv`. It queries the public API in batches. Stop and retry later on rate limits. Network failures are incomplete checks. Review name changes manually and inspect non-arXiv records separately. For bulk changes, compare unique identifiers before and after and document replacements.

## Terminal conventions

Write paths directly in shell commands. For formulas in terminal replies, prefer `termtex` and copyable Unicode in a text code block, with stacked fractions where practical. If unavailable, use monospaced text.
