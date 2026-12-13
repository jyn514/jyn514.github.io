# Proposal outcomes from first non-draft submission

Observation cutoff: **December 10, 2026, 17:36:58 UTC**. The 2026 cohort is partial.
A cohort contains the distinct proposals whose selected clock started in that calendar year.
Ages of 1, 3, and 5 years mean 365, 1,095, and 1,825 days.

Each cell shows seven counts in order: **accepted / declined / postponed / superseded / closed without clear disposition / still waiting / not yet known**.
Declined includes author withdrawals and documented refusals at intake. The CSV keeps these separate and marks declines whose subtype is unknown.
Still waiting means no recorded exit by that age. Not yet known means the observation cutoff came before that age while the proposal was still waiting at the cutoff.
The seven counts add up to the **Proposals** column at every age.
A dash means the cohort has no known entries, not that it resolved every proposal.

The two Rust rows overlap: **all RFCs** includes the **T-lang** subset.
Go has no draft issue state, so its public opening and non-draft clocks are the same.
These are recorded outcomes: a final close without an acceptance/rejection record may still reflect a decision on the merits.

[Full counts, including accepted vs. rejected and other exit types](ready-outcomes.csv).
[Back to the charts](readiness.html).

## Readiness coverage by public opening year

This table uses the **public opening year**, even if readiness occurred in a later year.
“Not ready by cutoff” means the history is available but shows no non-draft submission by the cutoff.
“Unknown” means the archive cannot determine readiness. Only the ready counts enter the non-draft clock; the tables below group them by their readiness year.

| Opening year | Cohort | Ready | Not ready by cutoff | Unknown |
|---|---|---:|---:|---:|
| 2019 | Swift | 42 | 1 | 0 |
| 2019 | Rust (T-lang) | 38 | 0 | 0 |
| 2019 | Rust (all RFCs) | 83 | 0 | 0 |
| 2019 | Go (broad) | 137 | 0 | 0 |
| 2019 | Python | 14 | 0 | 0 |
| 2020 | Swift | 28 | 0 | 0 |
| 2020 | Rust (T-lang) | 35 | 0 | 0 |
| 2020 | Rust (all RFCs) | 95 | 1 | 0 |
| 2020 | Go (broad) | 96 | 0 | 0 |
| 2020 | Python | 22 | 0 | 0 |
| 2021 | Swift | 45 | 1 | 0 |
| 2021 | Rust (T-lang) | 20 | 0 | 0 |
| 2021 | Rust (all RFCs) | 72 | 0 | 0 |
| 2021 | Go (broad) | 70 | 0 | 0 |
| 2021 | Python | 17 | 0 | 0 |
| 2022 | Swift | 50 | 2 | 0 |
| 2022 | Rust (T-lang) | 35 | 0 | 0 |
| 2022 | Rust (all RFCs) | 76 | 1 | 0 |
| 2022 | Go (broad) | 62 | 0 | 0 |
| 2022 | Python | 17 | 0 | 0 |
| 2023 | Swift | 51 | 4 | 0 |
| 2023 | Rust (T-lang) | 61 | 1 | 0 |
| 2023 | Rust (all RFCs) | 116 | 3 | 0 |
| 2023 | Go (broad) | 79 | 0 | 0 |
| 2023 | Python | 17 | 1 | 0 |
| 2024 | Swift | 42 | 1 | 0 |
| 2024 | Rust (T-lang) | 66 | 0 | 0 |
| 2024 | Rust (all RFCs) | 104 | 0 | 0 |
| 2024 | Go (broad) | 79 | 0 | 0 |
| 2024 | Python | 19 | 0 | 0 |
| 2025 | Swift | 49 | 5 | 0 |
| 2025 | Rust (T-lang) | 41 | 0 | 0 |
| 2025 | Rust (all RFCs) | 69 | 1 | 0 |
| 2025 | Go (broad) | 63 | 0 | 0 |
| 2025 | Python | 33 | 0 | 0 |
| 2026 | Swift | 72 | 4 | 0 |
| 2026 | Rust (T-lang) | 31 | 0 | 0 |
| 2026 | Rust (all RFCs) | 70 | 2 | 0 |
| 2026 | Go (broad) | 24 | 0 | 0 |
| 2026 | Python | 24 | 1 | 0 |

## 2019

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 42 | 10 / 0 / 0 / 0 / 2 / 30 / 0 | 16 / 1 / 0 / 0 / 2 / 23 / 0 | 22 / 2 / 0 / 0 / 7 / 11 / 0 | 23 / 2 / 0 / 0 / 7 / 10 / 0 | 24 / 2 / 0 / 0 / 12 / 4 / 0 |
| Rust (T-lang) | 38 | 4 / 0 / 1 / 0 / 2 / 31 / 0 | 7 / 0 / 4 / 0 / 3 / 24 / 0 | 9 / 1 / 4 / 0 / 7 / 17 / 0 | 9 / 2 / 6 / 0 / 17 / 4 / 0 | 9 / 2 / 6 / 0 / 17 / 4 / 0 |
| Rust (all RFCs) | 83 | 13 / 0 / 1 / 0 / 6 / 63 / 0 | 19 / 0 / 4 / 0 / 8 / 52 / 0 | 23 / 1 / 4 / 0 / 14 / 41 / 0 | 27 / 2 / 6 / 0 / 33 / 15 / 0 | 29 / 2 / 6 / 0 / 35 / 11 / 0 |
| Go (broad) | 137 | 0 / 40 / 0 / 0 / 14 / 83 / 0 | 0 / 75 / 0 / 0 / 21 / 41 / 0 | 0 / 93 / 0 / 0 / 23 / 21 / 0 | 1 / 93 / 0 / 0 / 25 / 18 / 0 | 1 / 93 / 0 / 1 / 29 / 13 / 0 |
| Python | 14 | 0 / 1 / 0 / 0 / 1 / 12 / 0 | 4 / 2 / 0 / 0 / 1 / 7 / 0 | 7 / 2 / 0 / 0 / 1 / 4 / 0 | 9 / 3 / 0 / 0 / 1 / 1 / 0 | 9 / 3 / 0 / 0 / 1 / 1 / 0 |

## 2020

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 28 | 6 / 1 / 0 / 1 / 1 / 19 / 0 | 10 / 1 / 0 / 1 / 3 / 13 / 0 | 18 / 1 / 0 / 1 / 3 / 5 / 0 | 18 / 1 / 0 / 1 / 7 / 1 / 0 | 18 / 1 / 0 / 1 / 7 / 1 / 0 |
| Rust (T-lang) | 35 | 1 / 0 / 0 / 0 / 1 / 33 / 0 | 6 / 0 / 0 / 0 / 2 / 27 / 0 | 11 / 2 / 2 / 1 / 5 / 14 / 0 | 13 / 3 / 2 / 2 / 7 / 8 / 0 | 13 / 3 / 2 / 2 / 7 / 8 / 0 |
| Rust (all RFCs) | 95 | 15 / 0 / 0 / 0 / 11 / 69 / 0 | 24 / 0 / 0 / 0 / 18 / 53 / 0 | 35 / 2 / 2 / 1 / 28 / 27 / 0 | 38 / 3 / 2 / 2 / 34 / 16 / 0 | 39 / 3 / 2 / 2 / 36 / 13 / 0 |
| Go (broad) | 96 | 0 / 11 / 0 / 0 / 13 / 72 / 0 | 0 / 53 / 0 / 0 / 25 / 18 / 0 | 0 / 56 / 0 / 0 / 25 / 15 / 0 | 0 / 56 / 0 / 0 / 31 / 9 / 0 | 0 / 58 / 0 / 1 / 32 / 5 / 0 |
| Python | 22 | 3 / 0 / 0 / 0 / 2 / 17 / 0 | 6 / 0 / 0 / 0 / 2 / 14 / 0 | 11 / 4 / 0 / 1 / 2 / 4 / 0 | 12 / 6 / 0 / 1 / 2 / 1 / 0 | 12 / 6 / 0 / 1 / 2 / 1 / 0 |

## 2021

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 44 | 8 / 0 / 0 / 0 / 1 / 35 / 0 | 20 / 1 / 0 / 0 / 3 / 20 / 0 | 31 / 1 / 0 / 2 / 6 / 4 / 0 | 32 / 1 / 0 / 2 / 6 / 3 / 0 | 32 / 1 / 0 / 2 / 6 / 3 / 0 |
| Rust (T-lang) | 20 | 2 / 3 / 0 / 0 / 0 / 15 / 0 | 5 / 3 / 1 / 0 / 0 / 11 / 0 | 7 / 4 / 1 / 0 / 0 / 8 / 0 | 7 / 5 / 1 / 0 / 0 / 7 / 0 | 7 / 5 / 1 / 0 / 2 / 5 / 0 |
| Rust (all RFCs) | 72 | 17 / 3 / 0 / 0 / 4 / 48 / 0 | 27 / 3 / 1 / 0 / 4 / 37 / 0 | 35 / 4 / 1 / 0 / 8 / 24 / 0 | 36 / 5 / 1 / 0 / 14 / 16 / 0 | 37 / 5 / 1 / 0 / 16 / 13 / 0 |
| Go (broad) | 70 | 2 / 7 / 0 / 0 / 8 / 53 / 0 | 2 / 35 / 0 / 0 / 10 / 23 / 0 | 4 / 45 / 0 / 1 / 10 / 10 / 0 | 4 / 45 / 0 / 1 / 13 / 7 / 0 | 6 / 46 / 0 / 1 / 13 / 4 / 0 |
| Python | 17 | 0 / 0 / 0 / 0 / 1 / 16 / 0 | 3 / 2 / 0 / 0 / 2 / 10 / 0 | 6 / 2 / 0 / 0 / 2 / 7 / 0 | 9 / 2 / 0 / 0 / 2 / 4 / 0 | 10 / 2 / 0 / 0 / 2 / 3 / 0 |

## 2022

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 50 | 6 / 0 / 0 / 0 / 2 / 42 / 0 | 27 / 0 / 0 / 0 / 3 / 20 / 0 | 39 / 0 / 0 / 0 / 4 / 7 / 0 | 40 / 0 / 0 / 1 / 5 / 4 / 0 | 40 / 0 / 0 / 2 / 5 / 0 / 3 |
| Rust (T-lang) | 35 | 6 / 0 / 0 / 0 / 1 / 28 / 0 | 11 / 1 / 0 / 0 / 2 / 21 / 0 | 15 / 2 / 0 / 0 / 4 / 14 / 0 | 17 / 2 / 0 / 1 / 5 / 10 / 0 | 17 / 2 / 0 / 2 / 6 / 0 / 8 |
| Rust (all RFCs) | 76 | 10 / 0 / 0 / 0 / 11 / 55 / 0 | 19 / 1 / 0 / 0 / 12 / 44 / 0 | 25 / 2 / 0 / 0 / 17 / 32 / 0 | 28 / 2 / 0 / 1 / 26 / 19 / 0 | 28 / 2 / 0 / 2 / 28 / 0 / 16 |
| Go (broad) | 62 | 1 / 12 / 0 / 0 / 7 / 42 / 0 | 5 / 29 / 0 / 0 / 8 / 20 / 0 | 5 / 37 / 0 / 0 / 9 / 11 / 0 | 5 / 37 / 0 / 0 / 12 / 8 / 0 | 5 / 37 / 0 / 0 / 12 / 0 / 8 |
| Python | 17 | 0 / 0 / 0 / 0 / 0 / 17 / 0 | 4 / 0 / 0 / 0 / 0 / 13 / 0 | 13 / 1 / 0 / 0 / 0 / 3 / 0 | 15 / 1 / 0 / 0 / 0 / 1 / 0 | 15 / 2 / 0 / 0 / 0 / 0 / 0 |

## 2023

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 51 | 4 / 0 / 0 / 0 / 3 / 44 / 0 | 18 / 0 / 0 / 1 / 4 / 28 / 0 | 27 / 0 / 0 / 3 / 6 / 15 / 0 | 27 / 0 / 0 / 3 / 12 / 9 / 0 | 27 / 0 / 0 / 3 / 12 / 0 / 9 |
| Rust (T-lang) | 61 | 2 / 1 / 0 / 0 / 6 / 52 / 0 | 6 / 1 / 0 / 0 / 9 / 45 / 0 | 17 / 2 / 0 / 0 / 11 / 31 / 0 | 20 / 2 / 0 / 0 / 14 / 24 / 1 | 20 / 2 / 0 / 1 / 16 / 0 / 22 |
| Rust (all RFCs) | 116 | 5 / 1 / 0 / 0 / 15 / 95 / 0 | 15 / 1 / 0 / 0 / 21 / 79 / 0 | 33 / 2 / 0 / 0 / 26 / 55 / 0 | 39 / 2 / 0 / 0 / 32 / 42 / 1 | 39 / 2 / 0 / 1 / 34 / 0 / 40 |
| Go (broad) | 79 | 2 / 13 / 0 / 0 / 8 / 56 / 0 | 6 / 47 / 0 / 0 / 11 / 15 / 0 | 7 / 50 / 0 / 0 / 12 / 10 / 0 | 7 / 50 / 0 / 0 / 12 / 9 / 1 | 7 / 50 / 0 / 0 / 12 / 0 / 10 |
| Python | 17 | 0 / 0 / 0 / 0 / 2 / 15 / 0 | 2 / 1 / 0 / 0 / 2 / 12 / 0 | 4 / 3 / 0 / 0 / 2 / 8 / 0 | 7 / 6 / 0 / 0 / 3 / 1 / 0 | 7 / 6 / 0 / 0 / 3 / 0 / 1 |

## 2024

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 41 | 5 / 0 / 0 / 0 / 2 / 34 / 0 | 27 / 0 / 0 / 0 / 2 / 12 / 0 | 35 / 0 / 0 / 0 / 3 / 3 / 0 | 35 / 0 / 0 / 1 / 4 / 0 / 1 | 35 / 0 / 0 / 1 / 4 / 0 / 1 |
| Rust (T-lang) | 66 | 7 / 0 / 0 / 0 / 4 / 55 / 0 | 12 / 0 / 0 / 0 / 6 / 48 / 0 | 17 / 1 / 0 / 0 / 6 / 42 / 0 | 20 / 1 / 0 / 0 / 7 / 0 / 38 | 20 / 1 / 0 / 0 / 7 / 0 / 38 |
| Rust (all RFCs) | 104 | 16 / 1 / 0 / 0 / 10 / 77 / 0 | 25 / 2 / 0 / 0 / 13 / 64 / 0 | 34 / 3 / 1 / 1 / 16 / 49 / 0 | 37 / 3 / 1 / 1 / 19 / 0 / 43 | 37 / 3 / 1 / 1 / 19 / 0 / 43 |
| Go (broad) | 79 | 0 / 26 / 0 / 0 / 13 / 40 / 0 | 0 / 52 / 0 / 0 / 16 / 11 / 0 | 2 / 58 / 0 / 0 / 16 / 3 / 0 | 2 / 58 / 0 / 0 / 17 / 0 / 2 | 2 / 58 / 0 / 0 / 17 / 0 / 2 |
| Python | 18 | 0 / 1 / 0 / 0 / 2 / 15 / 0 | 3 / 3 / 0 / 0 / 2 / 10 / 0 | 8 / 3 / 0 / 0 / 2 / 5 / 0 | 9 / 4 / 0 / 0 / 2 / 0 / 3 | 9 / 4 / 0 / 0 / 2 / 0 / 3 |

## 2025

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 49 | 5 / 0 / 0 / 0 / 1 / 43 / 0 | 29 / 1 / 0 / 0 / 1 / 18 / 0 | 36 / 1 / 0 / 1 / 2 / 9 / 0 | 37 / 1 / 0 / 2 / 2 / 0 / 7 | 37 / 1 / 0 / 2 / 2 / 0 / 7 |
| Rust (T-lang) | 41 | 0 / 0 / 0 / 0 / 2 / 39 / 0 | 1 / 0 / 0 / 0 / 3 / 37 / 0 | 4 / 2 / 0 / 0 / 4 / 30 / 1 | 5 / 2 / 0 / 0 / 5 / 0 / 29 | 5 / 2 / 0 / 0 / 5 / 0 / 29 |
| Rust (all RFCs) | 69 | 4 / 0 / 0 / 1 / 9 / 55 / 0 | 9 / 0 / 0 / 1 / 10 / 49 / 0 | 16 / 2 / 0 / 1 / 12 / 37 / 1 | 17 / 2 / 0 / 2 / 13 / 0 / 35 | 17 / 2 / 0 / 2 / 13 / 0 / 35 |
| Go (broad) | 63 | 0 / 38 / 0 / 0 / 10 / 15 / 0 | 2 / 43 / 0 / 0 / 10 / 8 / 0 | 2 / 46 / 0 / 0 / 10 / 3 / 2 | 2 / 46 / 0 / 0 / 10 / 0 / 5 | 2 / 46 / 0 / 0 / 10 / 0 / 5 |
| Python | 32 | 1 / 0 / 0 / 0 / 4 / 27 / 0 | 3 / 1 / 0 / 0 / 4 / 24 / 0 | 11 / 3 / 0 / 0 / 4 / 12 / 2 | 12 / 4 / 0 / 0 / 4 / 0 / 12 | 12 / 4 / 0 / 0 / 4 / 0 / 12 |

## 2026 (partial)

| Cohort | Proposals | 30 days | 90 days | 1 year | 3 years | 5 years |
|---|---:|---:|---:|---:|---:|---:|
| Swift | 74 | 7 / 0 / 0 / 0 / 0 / 60 / 7 | 33 / 2 / 0 / 0 / 0 / 20 / 19 | 43 / 2 / 0 / 0 / 0 / 0 / 29 | 43 / 2 / 0 / 0 / 0 / 0 / 29 | 43 / 2 / 0 / 0 / 0 / 0 / 29 |
| Rust (T-lang) | 31 | 1 / 0 / 0 / 0 / 3 / 27 / 0 | 4 / 0 / 0 / 0 / 5 / 17 / 5 | 4 / 0 / 0 / 0 / 8 / 0 / 19 | 4 / 0 / 0 / 0 / 8 / 0 / 19 | 4 / 0 / 0 / 0 / 8 / 0 / 19 |
| Rust (all RFCs) | 70 | 6 / 2 / 0 / 0 / 13 / 47 / 2 | 15 / 2 / 0 / 0 / 17 / 29 / 7 | 17 / 5 / 0 / 0 / 21 / 0 / 27 | 17 / 5 / 0 / 0 / 21 / 0 / 27 | 17 / 5 / 0 / 0 / 21 / 0 / 27 |
| Go (broad) | 24 | 0 / 9 / 0 / 0 / 5 / 9 / 1 | 1 / 11 / 0 / 0 / 7 / 3 / 2 | 1 / 12 / 0 / 0 / 7 / 0 / 4 | 1 / 12 / 0 / 0 / 7 / 0 / 4 | 1 / 12 / 0 / 0 / 7 / 0 / 4 |
| Python | 26 | 1 / 1 / 0 / 0 / 1 / 23 / 0 | 1 / 1 / 0 / 0 / 1 / 18 / 5 | 2 / 1 / 0 / 0 / 1 / 0 / 22 | 2 / 1 / 0 / 0 / 1 / 0 / 22 | 2 / 1 / 0 / 0 / 1 / 0 / 22 |
