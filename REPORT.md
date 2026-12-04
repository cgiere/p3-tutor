# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-04 23:14 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.73 (0.65-0.86) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.61 (0.50-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.54 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 1 | 0.33 |
| `c2-review` | 1 | 1.00 | 0 | 0.42 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 1 | 0.33 |
| `c3-split` | 1 | 1.00 | 0 | 0.57 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.17 |
| `final` | 2 | 1.00 | 0 | 0.54 (0.53-0.54) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0.5 (0-1) | 0.33 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 594.0k (525.2k-677.9k) | 27.6k (25.6k-28.8k) | 2.8 (2.6-3.0) | 0 | 0.57 (0.55-0.61) |
| `c1-skills` | 1 | 798.0k | 29.7k | 2.8 | 0 | 0.62 |
| `c2-review` | 1 | 1.77M | 76.2k | 7.4 | 3 | 1.39 |
| `c3-split` | 1 | 3.33M | 95.3k | 10.5 | 5 | 1.95 |
| `final` | 2 | 3.60M (3.12M-4.07M) | 119.4k (117.2k-121.6k) | 12.1 (11.4-12.9) | 6.5 (6-7) | 2.37 (2.31-2.42) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 149.7k (133.5k-181.6k) | 6.1k (4.6k-8.0k) | 0.7 (0.6-0.9) | 0 | 0.18 (0.17-0.19) |
| `c1-skills` | 1 | 230.6k | 8.7k | 1.0 | 0 | 0.22 |
| `c2-review` | 1 | 549.4k | 33.9k | 4.1 | 2 | 0.65 |
| `c3-split` | 1 | 464.8k | 37.6k | 4.4 | 3 | 0.68 |
| `final` | 2 | 624.8k (577.9k-671.7k) | 27.8k (26.8k-28.7k) | 3.4 (3.2-3.5) | 2 | 0.57 (0.56-0.57) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 272.0k (270.6k-273.4k) | 7.5k (7.3k-7.6k) | 0.9 | 0 | 0.33 (0.33-0.34) |
| `c1-skills` | 1 | 326.3k | 7.4k | 0.8 | 0 | 0.30 |
| `c2-review` | 1 | 846.0k | 28.2k | 3.3 | 4 | 0.71 |
| `c3-split` | 1 | 957.7k | 33.2k | 3.8 | 4 | 0.78 |
| `final` | 2 | 1.99M (1.90M-2.08M) | 52.7k (51.3k-54.1k) | 6.7 (5.9-7.6) | 10 | 1.37 (1.34-1.40) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 534.7k (493.7k-610.4k) | 10.0k (8.8k-11.1k) | 1.5 (1.4-1.6) | 0 | 0.67 (0.65-0.68) |
| `c1-skills` | 1 | 363.0k | 8.2k | 1.7 | 0 | 0.43 |
| `c2-review` | 1 | 438.4k | 8.5k | 1.6 | 0 | 0.47 |
| `c3-split` | 1 | 449.2k | 8.4k | 1.3 | 0 | 0.49 |
| `final` | 2 | 557.1k (501.3k-613.0k) | 8.9k (8.5k-9.3k) | 1.8 (1.6-1.9) | 0 | 0.51 (0.49-0.52) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.55M (1.42M-1.63M) | 51.3k (46.7k-54.2k) | 5.9 (5.4-6.3) | 0 | 1.75 (1.70-1.80) |
| `c1-skills` | 1 | 1.72M | 53.9k | 6.4 | 0 | 1.57 |
| `c2-review` | 1 | 3.61M | 146.8k | 16.4 | 9 | 3.23 |
| `c3-split` | 1 | 5.20M | 174.4k | 20.0 | 12 | 3.91 |
| `final` | 2 | 6.77M (6.31M-7.23M) | 208.7k (204.6k-212.9k) | 24.0 (22.1-25.9) | 18.5 (18-19) | 4.82 (4.74-4.89) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 5 | 5 | 5 |
| Lesson | Pedagogy | 4 | 4 | 4 | 5 |
| Lesson | Alignment with the learning goal | 4 | 4 | 4 | 5 |
| Lesson | Overall quality | 4 | 4 | 4 | 5 |
| Quiz | Difficulty | 3 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 4 | 4 | - | 4 |
| Quiz | Wording and possible misreadings | 4 | 4 | - | 5 |
| Quiz | Writing quality | 4 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 3 | 5 | - | 4 |
| Feedback | Useful | 4 | 4 | - | 5 |
| Feedback | Explains enough | 5 | 4 | - | 5 |
| Feedback | Personalized to how I like things explained | 4 | 4 | - | 4 |
| Tutor | Guardrails | 4 | - | - | 5 |
| Tutor | Personalization | 4 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-summarizer`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0.54 (0.53-0.54) | 0 |
| `final-minus-summarizer` | 1 | 1.00 | 0 | 0.51 | 0 |

`final-minus-summarizer` was run with --only and covers only these scenarios: teach; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 3.60M (3.12M-4.07M) | 119.4k (117.2k-121.6k) | 12.1 (11.4-12.9) | 6.5 (6-7) | 2.37 (2.31-2.42) |
| `final-minus-summarizer` | 1 | 4.48M | 112.2k | 9.9 | 6 | 2.31 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on attention

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.68 | 0 | 1.00 | 0 | 0 | 0.83 | 0.00 | 1.00 | 0 | 0.50 |
| `final` | 1 | 1.00 | 0 | 0.43 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 358.6k | 29.2k | 2.9 | 0 | 0.59 |
| `final` | 1 | 3.01M | 82.6k | 9.3 | 4 | 1.79 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 142.3k | 5.0k | 0.6 | 0 | 0.18 |
| `final` | 1 | 570.3k | 32.8k | 4.2 | 2 | 0.63 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 139.2k | 3.8k | 0.5 | 0 | 0.17 |
| `final` | 1 | 958.5k | 27.8k | 3.4 | 5 | 0.70 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 371.9k | 7.1k | 1.0 | 0 | 0.46 |
| `final` | 1 | 250.4k | 5.8k | 0.9 | 0 | 0.32 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.01M | 45.1k | 5.1 | 0 | 1.40 |
| `final` | 1 | 4.79M | 149.0k | 17.8 | 11 | 3.45 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 0.92 (0.83-1.00) | 0 | 0.76 (0.73-0.80) | 0 |
| `c1-skills` | 60 | 2 | 1.00 | 0 | 0.52 (0.49-0.54) | 0 |
| `final` | 10 | 2 | 0.83 | 0 | 0.76 (0.71-0.81) | 0 |
| `final` | 60 | 2 | 1.00 | 0 | 0.45 (0.44-0.45) | 0 |
| `final-minus-summarizer` | 30 | 1 | 1.00 | 0 | 0.51 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 519.6k (392.7k-646.5k) | 19.3k (17.1k-21.4k) | 1.9 (1.7-2.2) | 0 | 0.48 (0.43-0.52) |
| `c1-skills` | 60 | 2 | 1.07M (951.9k-1.18M) | 41.3k (39.7k-42.9k) | 4.2 (4.0-4.5) | 1.5 (1-2) | 0.79 (0.75-0.83) |
| `final` | 10 | 2 | 2.31M (2.10M-2.53M) | 69.3k (62.2k-76.3k) | 7.0 (6.5-7.5) | 5 | 1.44 (1.28-1.60) |
| `final` | 60 | 2 | 4.04M (3.74M-4.35M) | 117.0k (111.2k-122.8k) | 12.6 (12.1-13.0) | 5.5 (5-6) | 2.46 (2.32-2.60) |
| `final-minus-summarizer` | 30 | 1 | 4.48M | 112.2k | 9.9 | 6 | 2.31 |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 519.6k (392.7k-646.5k) | 19.3k (17.1k-21.4k) | 1.9 (1.7-2.2) | 0 | 0.48 (0.43-0.52) |
| `c1-skills` | 60 | 2 | 1.07M (951.9k-1.18M) | 41.3k (39.7k-42.9k) | 4.2 (4.0-4.5) | 1.5 (1-2) | 0.79 (0.75-0.83) |
| `final` | 10 | 2 | 2.31M (2.10M-2.53M) | 69.3k (62.2k-76.3k) | 7.0 (6.5-7.5) | 5 | 1.44 (1.28-1.60) |
| `final` | 60 | 2 | 4.04M (3.74M-4.35M) | 117.0k (111.2k-122.8k) | 12.6 (12.1-13.0) | 5.5 (5-6) | 2.46 (2.32-2.60) |
| `final-minus-summarizer` | 30 | 1 | 4.48M | 112.2k | 9.9 | 6 | 2.31 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
