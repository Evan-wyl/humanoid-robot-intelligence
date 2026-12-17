# Catalog review · 2026-12-16

The starting point was commit `aa625d3`. Counts use the unversioned arXiv ID or the full external URL. They measure source records, not distinct research projects.

| Measure | Before | After |
| --- | ---: | ---: |
| Active topic files | 38 | 36 |
| Listed entries | 878 | 870 |
| Unique sources | 840 | 840 |
| arXiv IDs | 823 | 826 |
| Other sources | 17 | 14 |
| Repeated entries within one file | 10 | 0 |

## Title and link review

Compared all 823 original arXiv IDs with current abstract-page titles. After allowing for plain-text math, 39 entries across 38 IDs differed. Most were revisions. For example, compare [VIGOR v1](https://arxiv.org/abs/2602.16511v1) with [the current title](https://arxiv.org/abs/2602.16511). The two names for [OneSteer](https://arxiv.org/abs/2610.41354) shared one ID. [PHUMA](https://arxiv.org/abs/2510.26236) now has the same title in both lists. The final letter in [this navigation title](https://arxiv.org/abs/2608.10220) was outside the Markdown link.

Checked the other sources against PDFs, publication metadata or indexed publisher records. Some publishers restricted direct access. These checks establish bibliographic correspondence and do not guarantee downloads. Five external targets changed.

| Original target | Replacement and reason |
| --- | --- |
| [SeeBFM PDF](https://capfab.github.io/seebfm-media/seebfm.pdf) | HTTP 404. [arXiv](https://arxiv.org/abs/2612.20633) also restores the title separator. |
| [Being-M0.7 PDF](https://research.beingbeyond.com/being-m07/being-m07.pdf) | HTTP 404. [arXiv](https://arxiv.org/abs/2610.11283) |
| [InternVLA-N1 PDF](https://internrobotics.github.io/internvla-n1.github.io/static/pdfs/InternVLA_N1.pdf) | HTTP 404. The [authors' model card](https://huggingface.co/InternRobotics/InternVLA-N1-wo-dagger/blob/main/README.md) provides the project title. A working report PDF remains unconfirmed. |
| [HumanoidMimicGen submission](https://openreview.net/forum?id=ekzk7TSLKr) | [Public preprint](https://arxiv.org/abs/2605.27724) with a shorter title than the [submission PDF](https://openreview.net/pdf/344464ddd2fee27e325ce34bf567492287f29780.pdf) |
| [Two-phase training submission](https://openreview.net/pdf?id=O0oK2bVist) | [Published proceedings](https://proceedings.mlr.press/v270/cui25a.html), dated 2025 |

The [thesis](https://arxiv.org/abs/2606.26425) and [paper](https://arxiv.org/abs/2609.01518) on fast, resilient loco-manipulation share a title. Both IDs are retained.

## Classification review

The review focused on overlapping topics and candidate misclassifications using titles and selected abstracts. It did not include a full-text review of every work.

- Consolidated tracking and teleoperation under control and multi-agent interaction under tasks. Removed 11 root-level and 11 nested forwarding pages after checking their destinations and internal links. The former `general-policy/` topics now live in `models/`, `policies/` and `control/`.
- Separated human motion recovery from editing. [Argus](https://arxiv.org/abs/2611.35124) measures human movement. [PRIMO](https://arxiv.org/abs/2609.23610) estimates robot motion and belongs with perception.
- Separated training example generation from policy motion synthesis. [HuGEM](https://arxiv.org/abs/2612.05026) provides demonstrations, while [CoHuB](https://arxiv.org/abs/2609.34782) provides an evaluation environment.
- Kept cross-listings for independent contributions such as the dataset and evaluation protocol in [LocoMan](https://arxiv.org/abs/2612.01678).
