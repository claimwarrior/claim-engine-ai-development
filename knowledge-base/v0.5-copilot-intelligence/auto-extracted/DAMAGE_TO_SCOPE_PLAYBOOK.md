# Damage -> Estimate-Scope Feedback Map

**What this is:** for each observed damage type (and damage x building-material combination), the repair/estimate line-items that actually appeared in the filed estimates of the litigated cases showing that damage. Built from the photo damage-tags + estimate scope-terms of the clean 478-case library (379 cases carry an extractable estimate). **Use:** when the Inspection AI identifies damage in a new claim, this surfaces the scope items that winning-case estimates commonly included for that damage — i.e. candidate supplements an adjuster may have omitted — each with its real case-support and *lift* (how much more often it appears for this damage than across all estimates).

**Honesty / limits:** association, not causation — this reports what estimates *contained*, not what a given claim *should* contain; outcomes (won/settled) are not in the free court docs, so "winning-case" = "litigated-case estimate," not a proven award. Every figure is a raw case count. Verify each line against the actual policy, peril, and scope; a public adjuster/estimator signs off. Generic line-items (repair, replace, remove, r&r, install, demolition, debris) appear in nearly every estimate and are listed separately as baseline, not as damage-specific signals.

## Damage x material — distinctive supplements

*Listed when >=5 cases share the damage+material and a line-item appears >=1.5x its baseline rate (>=3 cases).*

### impact on wood framing  — 141 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 66/141 | 47% | 1.69x |
| drywall | 40/141 | 28% | 1.65x |
| felt | 41/141 | 29% | 1.62x |
| ridge | 36/141 | 26% | 1.59x |

### water on wood framing  — 135 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 64/135 | 47% | 1.71x |
| drywall | 38/135 | 28% | 1.64x |
| felt | 39/135 | 29% | 1.61x |
| ridge | 35/135 | 26% | 1.61x |

### fire on wood framing  — 133 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 64/133 | 48% | 1.74x |
| drywall | 39/133 | 29% | 1.71x |
| ridge | 36/133 | 27% | 1.68x |
| felt | 39/133 | 29% | 1.63x |

### rot decay on wood framing  — 126 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 63/126 | 50% | 1.80x |
| drywall | 37/126 | 29% | 1.71x |
| felt | 38/126 | 30% | 1.68x |
| mitigation | 46/126 | 36% | 1.54x |
| ridge | 31/126 | 25% | 1.53x |

### impact on tile  — 115 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 33/115 | 29% | 1.67x |
| containment | 47/115 | 41% | 1.60x |
| paint | 49/115 | 43% | 1.54x |

### wind on wood framing  — 115 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 61/115 | 53% | 1.91x |
| ridge | 33/115 | 29% | 1.78x |
| drywall | 35/115 | 30% | 1.77x |
| felt | 32/115 | 28% | 1.55x |
| flashing | 37/115 | 32% | 1.54x |

### water on tile  — 114 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 48/114 | 42% | 1.65x |
| drywall | 32/114 | 28% | 1.64x |
| paint | 50/114 | 44% | 1.58x |
| mitigation | 42/114 | 37% | 1.55x |

### fire on tile  — 112 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 33/112 | 30% | 1.72x |
| containment | 47/112 | 42% | 1.64x |
| paint | 50/112 | 45% | 1.61x |
| mitigation | 40/112 | 36% | 1.50x |
| ridge | 27/112 | 24% | 1.50x |

### rot decay on tile  — 111 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 33/111 | 30% | 1.73x |
| containment | 47/111 | 42% | 1.65x |
| paint | 50/111 | 45% | 1.63x |
| mitigation | 41/111 | 37% | 1.56x |
| felt | 30/111 | 27% | 1.51x |

### impact on metal  — 105 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 30/105 | 29% | 2.41x |
| membrane | 30/105 | 29% | 2.21x |
| ridge | 32/105 | 30% | 1.89x |
| flashing | 41/105 | 39% | 1.87x |
| paint | 52/105 | 50% | 1.79x |
| containment | 43/105 | 41% | 1.60x |
| insulation | 59/105 | 56% | 1.59x |

### water on metal  — 104 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 30/104 | 29% | 2.43x |
| ridge | 33/104 | 32% | 1.97x |
| paint | 51/104 | 49% | 1.77x |
| flashing | 38/104 | 36% | 1.75x |
| containment | 44/104 | 42% | 1.65x |
| felt | 30/104 | 29% | 1.61x |
| insulation | 58/104 | 56% | 1.58x |

### ponding on wood framing  — 103 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| felt | 31/103 | 30% | 1.68x |
| paint | 46/103 | 45% | 1.61x |

### settlement on wood framing  — 100 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 20/100 | 20% | 1.68x |
| paint | 45/100 | 45% | 1.62x |
| mitigation | 37/100 | 37% | 1.56x |
| gutter | 21/100 | 21% | 1.53x |

### wind on tile  — 99 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 32/99 | 32% | 1.88x |
| paint | 47/99 | 48% | 1.71x |
| containment | 43/99 | 43% | 1.70x |
| flashing | 33/99 | 33% | 1.60x |
| ridge | 25/99 | 25% | 1.57x |
| seal | 48/99 | 48% | 1.52x |
| insulation | 53/99 | 54% | 1.51x |

### fire on metal  — 97 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| ridge | 32/97 | 33% | 2.05x |
| paint | 52/97 | 54% | 1.94x |
| drywall | 30/97 | 31% | 1.80x |
| felt | 31/97 | 32% | 1.78x |
| containment | 43/97 | 44% | 1.73x |
| flashing | 35/97 | 36% | 1.73x |
| insulation | 54/97 | 56% | 1.57x |

### corrosion on wood framing  — 97 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 49/97 | 50% | 1.82x |
| ridge | 27/97 | 28% | 1.73x |
| felt | 30/97 | 31% | 1.72x |
| mitigation | 39/97 | 40% | 1.69x |
| containment | 41/97 | 42% | 1.65x |
| drywall | 26/97 | 27% | 1.56x |

### wind on metal  — 95 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 28/95 | 30% | 2.48x |
| gutter | 29/95 | 30% | 2.22x |
| ridge | 32/95 | 34% | 2.09x |
| flashing | 38/95 | 40% | 1.92x |
| paint | 48/95 | 50% | 1.82x |
| containment | 41/95 | 43% | 1.69x |
| insulation | 53/95 | 56% | 1.58x |

### ponding on tile  — 95 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 42/95 | 44% | 1.73x |
| mitigation | 35/95 | 37% | 1.55x |
| paint | 40/95 | 42% | 1.52x |

### settlement on tile  — 95 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 42/95 | 44% | 1.73x |
| drywall | 26/95 | 27% | 1.60x |
| mitigation | 35/95 | 37% | 1.55x |

### rot decay on metal  — 94 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 28/94 | 30% | 2.51x |
| paint | 49/94 | 52% | 1.88x |
| ridge | 28/94 | 30% | 1.85x |
| felt | 30/94 | 32% | 1.78x |
| containment | 42/94 | 45% | 1.75x |
| flashing | 33/94 | 35% | 1.68x |
| mitigation | 34/94 | 36% | 1.52x |
| insulation | 50/94 | 53% | 1.50x |

### corrosion on tile  — 90 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 44/90 | 49% | 1.91x |
| paint | 40/90 | 44% | 1.60x |
| flashing | 29/90 | 32% | 1.55x |
| drywall | 24/90 | 27% | 1.55x |
| insulation | 49/90 | 54% | 1.54x |
| mitigation | 33/90 | 37% | 1.54x |

### tear on wood framing  — 87 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 24/87 | 28% | 2.32x |
| paint | 50/87 | 58% | 2.07x |
| drywall | 28/87 | 32% | 1.88x |
| felt | 29/87 | 33% | 1.86x |
| containment | 37/87 | 42% | 1.66x |
| flashing | 30/87 | 34% | 1.65x |
| seal | 43/87 | 49% | 1.55x |
| mitigation | 32/87 | 37% | 1.55x |

### impact on siding  — 86 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 25/86 | 29% | 2.12x |
| ridge | 23/86 | 27% | 1.66x |
| seal | 44/86 | 51% | 1.60x |
| flashing | 27/86 | 31% | 1.51x |

### tear on metal  — 84 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 45/84 | 54% | 1.93x |
| ridge | 26/84 | 31% | 1.92x |
| flashing | 33/84 | 39% | 1.88x |
| drywall | 27/84 | 32% | 1.87x |
| felt | 28/84 | 33% | 1.86x |
| containment | 39/84 | 46% | 1.81x |
| insulation | 46/84 | 55% | 1.55x |
| mitigation | 31/84 | 37% | 1.55x |

### water on siding  — 81 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 26/81 | 32% | 2.34x |
| reset | 21/81 | 26% | 2.18x |
| seal | 42/81 | 52% | 1.62x |
| drywall | 21/81 | 26% | 1.51x |

### ponding on metal  — 78 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 20/78 | 26% | 2.16x |
| containment | 37/78 | 47% | 1.85x |
| paint | 36/78 | 46% | 1.67x |
| flashing | 27/78 | 35% | 1.66x |
| ridge | 20/78 | 26% | 1.59x |
| felt | 22/78 | 28% | 1.57x |

### corrosion on metal  — 78 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 24/78 | 31% | 2.59x |
| paint | 41/78 | 53% | 1.90x |
| containment | 38/78 | 49% | 1.90x |
| ridge | 23/78 | 30% | 1.83x |
| flashing | 27/78 | 35% | 1.66x |
| felt | 23/78 | 30% | 1.64x |
| insulation | 44/78 | 56% | 1.60x |
| mitigation | 29/78 | 37% | 1.57x |

### tear on tile  — 78 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 40/78 | 51% | 2.00x |
| reset | 17/78 | 22% | 1.84x |
| paint | 39/78 | 50% | 1.80x |
| drywall | 24/78 | 31% | 1.79x |
| flashing | 27/78 | 35% | 1.66x |
| felt | 23/78 | 30% | 1.64x |
| insulation | 44/78 | 56% | 1.60x |
| seal | 39/78 | 50% | 1.57x |
| mitigation | 28/78 | 36% | 1.51x |

### fire on siding  — 76 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 21/76 | 28% | 2.01x |
| seal | 42/76 | 55% | 1.73x |
| ridge | 21/76 | 28% | 1.72x |
| drywall | 21/76 | 28% | 1.61x |
| flashing | 24/76 | 32% | 1.51x |

### settlement on metal  — 76 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 19/76 | 25% | 2.11x |
| containment | 36/76 | 47% | 1.85x |
| paint | 37/76 | 49% | 1.76x |
| felt | 22/76 | 29% | 1.61x |
| drywall | 21/76 | 28% | 1.61x |
| mitigation | 27/76 | 36% | 1.50x |

### rot decay on siding  — 75 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 20/75 | 27% | 2.25x |
| gutter | 22/75 | 29% | 2.14x |
| drywall | 22/75 | 29% | 1.71x |
| seal | 40/75 | 53% | 1.67x |

### hail on metal  — 73 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 18/73 | 25% | 2.08x |
| gutter | 19/73 | 26% | 1.90x |
| ridge | 22/73 | 30% | 1.87x |
| containment | 33/73 | 45% | 1.77x |
| flashing | 27/73 | 37% | 1.77x |
| paint | 34/73 | 47% | 1.68x |
| insulation | 40/73 | 55% | 1.55x |

### wind on siding  — 72 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 25/72 | 35% | 2.53x |
| reset | 21/72 | 29% | 2.46x |
| ridge | 21/72 | 29% | 1.81x |
| drywall | 22/72 | 31% | 1.78x |
| seal | 38/72 | 53% | 1.65x |
| paint | 32/72 | 44% | 1.60x |
| flashing | 24/72 | 33% | 1.60x |

### mold on tile  — 72 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 42/72 | 58% | 2.28x |
| mitigation | 29/72 | 40% | 1.70x |
| drywall | 21/72 | 29% | 1.70x |
| insulation | 42/72 | 58% | 1.65x |
| paint | 33/72 | 46% | 1.65x |
| flashing | 23/72 | 32% | 1.53x |

### mold on wood framing  — 71 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 19/71 | 27% | 2.25x |
| paint | 41/71 | 58% | 2.08x |
| containment | 35/71 | 49% | 1.93x |
| drywall | 23/71 | 32% | 1.89x |
| felt | 20/71 | 28% | 1.57x |
| flashing | 23/71 | 32% | 1.55x |
| mitigation | 26/71 | 37% | 1.54x |
| seal | 34/71 | 48% | 1.50x |

### hail on wood framing  — 70 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 19/70 | 27% | 1.98x |
| paint | 36/70 | 51% | 1.86x |
| containment | 31/70 | 44% | 1.73x |
| ridge | 19/70 | 27% | 1.69x |
| drywall | 19/70 | 27% | 1.58x |
| flashing | 22/70 | 31% | 1.51x |

### ponding on siding  — 70 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 18/70 | 26% | 2.17x |
| gutter | 20/70 | 29% | 2.08x |
| seal | 37/70 | 53% | 1.66x |
| flashing | 22/70 | 31% | 1.51x |
| felt | 19/70 | 27% | 1.51x |

### crack on metal  — 69 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 34/69 | 49% | 1.93x |
| flashing | 24/69 | 35% | 1.67x |
| paint | 31/69 | 45% | 1.62x |
| ridge | 18/69 | 26% | 1.62x |
| mitigation | 25/69 | 36% | 1.53x |
| insulation | 37/69 | 54% | 1.52x |
| drywall | 18/69 | 26% | 1.52x |

### crack on wood framing  — 68 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| decking | 18/68 | 26% | 2.95x |
| drywall | 24/68 | 35% | 2.06x |
| paint | 38/68 | 56% | 2.02x |
| containment | 33/68 | 48% | 1.90x |
| felt | 20/68 | 29% | 1.64x |
| flashing | 23/68 | 34% | 1.62x |
| mitigation | 26/68 | 38% | 1.61x |

### hail on tile  — 66 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 36/66 | 54% | 2.13x |
| overhead and profit | 13/66 | 20% | 1.62x |
| insulation | 36/66 | 54% | 1.54x |

### settlement on siding  — 66 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 18/66 | 27% | 1.99x |
| seal | 36/66 | 54% | 1.71x |
| drywall | 19/66 | 29% | 1.68x |

### impact on brick masonry  — 65 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 19/65 | 29% | 2.26x |
| gutter | 19/65 | 29% | 2.13x |
| paint | 36/65 | 55% | 2.00x |
| drywall | 19/65 | 29% | 1.70x |
| containment | 28/65 | 43% | 1.68x |
| flashing | 21/65 | 32% | 1.55x |

### corrosion on siding  — 65 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 21/65 | 32% | 2.35x |
| reset | 18/65 | 28% | 2.33x |
| seal | 37/65 | 57% | 1.78x |
| drywall | 18/65 | 28% | 1.61x |
| flashing | 21/65 | 32% | 1.55x |
| paint | 27/65 | 42% | 1.50x |
| containment | 25/65 | 38% | 1.50x |

### mold on metal  — 64 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 19/64 | 30% | 2.50x |
| containment | 36/64 | 56% | 2.20x |
| paint | 35/64 | 55% | 1.97x |
| ridge | 18/64 | 28% | 1.75x |
| drywall | 19/64 | 30% | 1.73x |
| flashing | 22/64 | 34% | 1.65x |
| seal | 32/64 | 50% | 1.57x |
| insulation | 35/64 | 55% | 1.55x |

### crack on tile  — 64 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 37/64 | 58% | 2.26x |
| drywall | 20/64 | 31% | 1.82x |
| membrane | 15/64 | 23% | 1.81x |
| paint | 30/64 | 47% | 1.69x |
| mitigation | 24/64 | 38% | 1.58x |
| insulation | 35/64 | 55% | 1.55x |
| flashing | 20/64 | 31% | 1.50x |

### water on brick masonry  — 63 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 19/63 | 30% | 2.33x |
| gutter | 18/63 | 29% | 2.08x |
| paint | 35/63 | 56% | 2.01x |
| containment | 27/63 | 43% | 1.67x |
| drywall | 18/63 | 29% | 1.67x |
| flashing | 20/63 | 32% | 1.52x |

### rot decay on brick masonry  — 60 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 18/60 | 30% | 2.32x |
| gutter | 18/60 | 30% | 2.19x |
| paint | 35/60 | 58% | 2.11x |
| containment | 27/60 | 45% | 1.76x |
| drywall | 18/60 | 30% | 1.75x |
| mitigation | 22/60 | 37% | 1.54x |

### tear on siding  — 60 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 22/60 | 37% | 2.67x |
| reset | 18/60 | 30% | 2.53x |
| felt | 18/60 | 30% | 1.67x |
| paint | 27/60 | 45% | 1.62x |
| flashing | 20/60 | 33% | 1.60x |
| containment | 24/60 | 40% | 1.56x |

### fire on brick masonry  — 58 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 17/58 | 29% | 2.27x |
| gutter | 17/58 | 29% | 2.14x |
| paint | 32/58 | 55% | 1.99x |
| containment | 28/58 | 48% | 1.89x |
| drywall | 16/58 | 28% | 1.61x |
| mitigation | 22/58 | 38% | 1.60x |

### water on concrete  — 57 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 19/57 | 33% | 2.58x |
| felt | 21/57 | 37% | 2.05x |
| paint | 32/57 | 56% | 2.03x |
| flashing | 24/57 | 42% | 2.02x |
| drywall | 18/57 | 32% | 1.84x |
| mitigation | 24/57 | 42% | 1.77x |
| insulation | 33/57 | 58% | 1.64x |
| seal | 28/57 | 49% | 1.54x |

### impact on concrete  — 56 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 19/56 | 34% | 2.62x |
| paint | 32/56 | 57% | 2.06x |
| flashing | 24/56 | 43% | 2.06x |
| felt | 20/56 | 36% | 1.99x |
| drywall | 18/56 | 32% | 1.87x |
| mitigation | 23/56 | 41% | 1.73x |
| insulation | 32/56 | 57% | 1.62x |
| seal | 28/56 | 50% | 1.57x |

### hail on siding  — 54 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 16/54 | 30% | 2.50x |
| gutter | 18/54 | 33% | 2.43x |
| ridge | 17/54 | 32% | 1.96x |
| flashing | 21/54 | 39% | 1.87x |
| seal | 28/54 | 52% | 1.62x |
| drywall | 15/54 | 28% | 1.62x |
| containment | 22/54 | 41% | 1.59x |
| paint | 23/54 | 43% | 1.54x |

### wind on brick masonry  — 54 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 18/54 | 33% | 2.58x |
| gutter | 16/54 | 30% | 2.16x |
| paint | 32/54 | 59% | 2.14x |
| containment | 25/54 | 46% | 1.81x |
| drywall | 16/54 | 30% | 1.73x |
| flashing | 17/54 | 32% | 1.51x |

### rot decay on concrete  — 54 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 18/54 | 33% | 2.58x |
| paint | 32/54 | 59% | 2.14x |
| felt | 20/54 | 37% | 2.06x |
| flashing | 22/54 | 41% | 1.95x |
| drywall | 18/54 | 33% | 1.94x |
| mitigation | 23/54 | 43% | 1.79x |
| seal | 28/54 | 52% | 1.62x |
| insulation | 30/54 | 56% | 1.57x |

### impact on flashing  — 53 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| flashing | 49/53 | 92% | 4.44x |
| dumpster | 19/53 | 36% | 4.38x |
| reset | 22/53 | 42% | 3.50x |
| membrane | 21/53 | 40% | 3.06x |
| ridge | 24/53 | 45% | 2.81x |
| drywall | 23/53 | 43% | 2.53x |
| insulation | 36/53 | 68% | 1.92x |
| paint | 26/53 | 49% | 1.77x |
| seal | 26/53 | 49% | 1.54x |

### fire on concrete  — 52 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 17/52 | 33% | 2.53x |
| paint | 31/52 | 60% | 2.15x |
| felt | 20/52 | 38% | 2.14x |
| flashing | 22/52 | 42% | 2.03x |
| drywall | 18/52 | 35% | 2.02x |
| mitigation | 23/52 | 44% | 1.86x |
| seal | 27/52 | 52% | 1.63x |
| insulation | 29/52 | 56% | 1.58x |
| containment | 20/52 | 38% | 1.50x |

### water on asphalt shingle  — 52 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 19/52 | 36% | 5.13x |
| gutter | 21/52 | 40% | 2.94x |
| reset | 18/52 | 35% | 2.92x |
| felt | 22/52 | 42% | 2.36x |
| ridge | 19/52 | 36% | 2.27x |
| flashing | 23/52 | 44% | 2.12x |
| paint | 24/52 | 46% | 1.67x |
| seal | 25/52 | 48% | 1.51x |

### impact on asphalt shingle  — 51 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 20/51 | 39% | 5.50x |
| reset | 18/51 | 35% | 2.97x |
| gutter | 20/51 | 39% | 2.86x |
| felt | 23/51 | 45% | 2.51x |
| flashing | 24/51 | 47% | 2.26x |
| ridge | 18/51 | 35% | 2.19x |
| paint | 24/51 | 47% | 1.70x |
| seal | 25/51 | 49% | 1.54x |

### water on flashing  — 51 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| soffit | 18/51 | 35% | 4.61x |
| flashing | 47/51 | 92% | 4.42x |
| reset | 21/51 | 41% | 3.47x |
| membrane | 20/51 | 39% | 3.03x |
| ridge | 23/51 | 45% | 2.80x |
| drywall | 22/51 | 43% | 2.52x |
| insulation | 36/51 | 71% | 2.00x |
| paint | 25/51 | 49% | 1.77x |
| seal | 25/51 | 49% | 1.54x |

### wind on asphalt shingle  — 50 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 19/50 | 38% | 5.33x |
| gutter | 21/50 | 42% | 3.06x |
| reset | 18/50 | 36% | 3.03x |
| felt | 22/50 | 44% | 2.45x |
| ridge | 19/50 | 38% | 2.36x |
| flashing | 23/50 | 46% | 2.21x |
| paint | 25/50 | 50% | 1.80x |
| seal | 26/50 | 52% | 1.63x |

### wind on flashing  — 49 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 19/49 | 39% | 4.74x |
| flashing | 46/49 | 94% | 4.50x |
| reset | 22/49 | 45% | 3.78x |
| membrane | 21/49 | 43% | 3.31x |
| ridge | 24/49 | 49% | 3.04x |
| drywall | 23/49 | 47% | 2.74x |
| insulation | 32/49 | 65% | 1.85x |
| paint | 25/49 | 51% | 1.84x |
| seal | 26/49 | 53% | 1.66x |

### ponding on brick masonry  — 49 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 14/49 | 29% | 2.08x |
| paint | 28/49 | 57% | 2.06x |
| containment | 24/49 | 49% | 1.91x |
| felt | 15/49 | 31% | 1.71x |
| drywall | 14/49 | 29% | 1.67x |
| mitigation | 19/49 | 39% | 1.63x |
| flashing | 16/49 | 33% | 1.57x |

### tear on brick masonry  — 49 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 31/49 | 63% | 2.28x |
| membrane | 13/49 | 26% | 2.05x |
| containment | 24/49 | 49% | 1.91x |
| drywall | 16/49 | 33% | 1.90x |
| felt | 16/49 | 33% | 1.82x |
| mitigation | 21/49 | 43% | 1.80x |

### wind on concrete  — 48 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 17/48 | 35% | 2.74x |
| paint | 30/48 | 62% | 2.26x |
| ridge | 17/48 | 35% | 2.20x |
| flashing | 21/48 | 44% | 2.10x |
| drywall | 17/48 | 35% | 2.07x |
| insulation | 29/48 | 60% | 1.71x |
| seal | 26/48 | 54% | 1.70x |
| mitigation | 19/48 | 40% | 1.67x |

### water on drywall  — 47 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 38/47 | 81% | 4.71x |
| reset | 22/47 | 47% | 3.94x |
| paint | 34/47 | 72% | 2.61x |
| flashing | 22/47 | 47% | 2.25x |
| felt | 19/47 | 40% | 2.25x |
| ridge | 17/47 | 36% | 2.25x |
| seal | 30/47 | 64% | 2.00x |
| insulation | 31/47 | 66% | 1.87x |
| mitigation | 17/47 | 36% | 1.52x |

### settlement on brick masonry  — 47 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 28/47 | 60% | 2.15x |
| gutter | 13/47 | 28% | 2.02x |
| containment | 24/47 | 51% | 2.00x |
| membrane | 12/47 | 26% | 1.97x |
| drywall | 14/47 | 30% | 1.74x |
| mitigation | 19/47 | 40% | 1.70x |
| felt | 14/47 | 30% | 1.66x |

### impact on drywall  — 46 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 37/46 | 80% | 4.69x |
| reset | 21/46 | 46% | 3.84x |
| paint | 33/46 | 72% | 2.59x |
| flashing | 23/46 | 50% | 2.40x |
| felt | 19/46 | 41% | 2.30x |
| ridge | 17/46 | 37% | 2.30x |
| seal | 30/46 | 65% | 2.04x |
| insulation | 30/46 | 65% | 1.84x |

### rot decay on drywall  — 46 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 38/46 | 83% | 4.82x |
| reset | 21/46 | 46% | 3.84x |
| paint | 34/46 | 74% | 2.67x |
| felt | 20/46 | 44% | 2.42x |
| flashing | 23/46 | 50% | 2.40x |
| ridge | 17/46 | 37% | 2.30x |
| seal | 30/46 | 65% | 2.04x |
| insulation | 29/46 | 63% | 1.78x |

### rot decay on flashing  — 46 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 19/46 | 41% | 5.05x |
| flashing | 43/46 | 94% | 4.48x |
| reset | 21/46 | 46% | 3.84x |
| membrane | 19/46 | 41% | 3.19x |
| ridge | 22/46 | 48% | 2.97x |
| drywall | 23/46 | 50% | 2.92x |
| paint | 25/46 | 54% | 1.96x |
| insulation | 31/46 | 67% | 1.91x |
| seal | 25/46 | 54% | 1.70x |

### corrosion on brick masonry  — 46 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 15/46 | 33% | 2.38x |
| membrane | 14/46 | 30% | 2.35x |
| paint | 29/46 | 63% | 2.28x |
| containment | 26/46 | 56% | 2.21x |
| drywall | 14/46 | 30% | 1.77x |
| ridge | 13/46 | 28% | 1.76x |
| mitigation | 19/46 | 41% | 1.74x |
| seal | 22/46 | 48% | 1.50x |

### wind on drywall  — 45 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 37/45 | 82% | 4.79x |
| reset | 22/45 | 49% | 4.12x |
| paint | 35/45 | 78% | 2.81x |
| ridge | 19/45 | 42% | 2.62x |
| flashing | 23/45 | 51% | 2.45x |
| felt | 19/45 | 42% | 2.35x |
| seal | 30/45 | 67% | 2.09x |
| insulation | 29/45 | 64% | 1.82x |

### fire on drywall  — 45 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 38/45 | 84% | 4.92x |
| reset | 22/45 | 49% | 4.12x |
| paint | 33/45 | 73% | 2.65x |
| ridge | 18/45 | 40% | 2.49x |
| flashing | 23/45 | 51% | 2.45x |
| felt | 19/45 | 42% | 2.35x |
| seal | 30/45 | 67% | 2.09x |
| insulation | 28/45 | 62% | 1.76x |

### fire on flashing  — 45 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 20/45 | 44% | 5.43x |
| flashing | 42/45 | 93% | 4.48x |
| reset | 22/45 | 49% | 4.12x |
| ridge | 24/45 | 53% | 3.31x |
| drywall | 23/45 | 51% | 2.98x |
| paint | 26/45 | 58% | 2.09x |
| insulation | 32/45 | 71% | 2.01x |
| seal | 25/45 | 56% | 1.74x |

### rot decay on asphalt shingle  — 45 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 18/45 | 40% | 5.61x |
| reset | 17/45 | 38% | 3.18x |
| gutter | 17/45 | 38% | 2.75x |
| felt | 21/45 | 47% | 2.60x |
| flashing | 21/45 | 47% | 2.24x |
| ridge | 16/45 | 36% | 2.21x |
| paint | 24/45 | 53% | 1.93x |
| seal | 23/45 | 51% | 1.60x |

### mold on siding  — 45 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 17/45 | 38% | 2.75x |
| downspout | 13/45 | 29% | 2.74x |
| reset | 14/45 | 31% | 2.62x |
| containment | 24/45 | 53% | 2.08x |
| paint | 23/45 | 51% | 1.84x |
| flashing | 15/45 | 33% | 1.60x |

### crack on siding  — 45 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| downspout | 13/45 | 29% | 2.74x |
| reset | 14/45 | 31% | 2.62x |
| gutter | 15/45 | 33% | 2.43x |
| drywall | 16/45 | 36% | 2.07x |
| paint | 23/45 | 51% | 1.84x |
| flashing | 17/45 | 38% | 1.81x |
| containment | 20/45 | 44% | 1.74x |
| seal | 22/45 | 49% | 1.53x |

### crack on brick masonry  — 45 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 13/45 | 29% | 2.23x |
| paint | 27/45 | 60% | 2.17x |
| drywall | 15/45 | 33% | 1.94x |
| containment | 22/45 | 49% | 1.91x |
| felt | 14/45 | 31% | 1.73x |
| flashing | 15/45 | 33% | 1.60x |
| mitigation | 17/45 | 38% | 1.59x |

### ponding on concrete  — 44 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 13/44 | 30% | 2.49x |
| paint | 25/44 | 57% | 2.05x |
| felt | 16/44 | 36% | 2.03x |
| flashing | 18/44 | 41% | 1.96x |
| mitigation | 20/44 | 46% | 1.91x |
| drywall | 14/44 | 32% | 1.86x |
| seal | 23/44 | 52% | 1.64x |
| containment | 18/44 | 41% | 1.60x |

### fire on asphalt shingle  — 43 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 16/43 | 37% | 5.22x |
| reset | 16/43 | 37% | 3.13x |
| felt | 21/43 | 49% | 2.72x |
| gutter | 16/43 | 37% | 2.71x |
| ridge | 18/43 | 42% | 2.60x |
| flashing | 22/43 | 51% | 2.45x |
| paint | 21/43 | 49% | 1.76x |
| seal | 22/43 | 51% | 1.60x |

### corrosion on concrete  — 42 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| paint | 28/42 | 67% | 2.41x |
| ridge | 16/42 | 38% | 2.37x |
| drywall | 16/42 | 38% | 2.22x |
| felt | 16/42 | 38% | 2.12x |
| mitigation | 21/42 | 50% | 2.11x |
| flashing | 18/42 | 43% | 2.06x |
| seal | 24/42 | 57% | 1.79x |
| insulation | 25/42 | 60% | 1.68x |
| containment | 18/42 | 43% | 1.67x |

### settlement on concrete  — 42 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 12/42 | 29% | 2.41x |
| paint | 25/42 | 60% | 2.15x |
| felt | 15/42 | 36% | 1.99x |
| drywall | 14/42 | 33% | 1.94x |
| mitigation | 18/42 | 43% | 1.80x |
| flashing | 14/42 | 33% | 1.60x |
| seal | 21/42 | 50% | 1.57x |

### hail on brick masonry  — 40 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| containment | 22/40 | 55% | 2.15x |
| membrane | 11/40 | 28% | 2.13x |
| paint | 23/40 | 58% | 2.08x |
| ridge | 13/40 | 32% | 2.02x |
| gutter | 11/40 | 28% | 2.00x |
| mitigation | 15/40 | 38% | 1.58x |

### ponding on asphalt shingle  — 40 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 15/40 | 38% | 5.26x |
| reset | 15/40 | 38% | 3.16x |
| gutter | 17/40 | 42% | 3.10x |
| felt | 18/40 | 45% | 2.51x |
| flashing | 20/40 | 50% | 2.40x |
| ridge | 14/40 | 35% | 2.17x |
| paint | 20/40 | 50% | 1.80x |
| seal | 22/40 | 55% | 1.72x |

### mold on brick masonry  — 40 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 14/40 | 35% | 2.71x |
| paint | 26/40 | 65% | 2.35x |
| containment | 23/40 | 58% | 2.25x |
| gutter | 12/40 | 30% | 2.19x |
| drywall | 14/40 | 35% | 2.04x |
| mitigation | 17/40 | 42% | 1.79x |
| seal | 21/40 | 52% | 1.64x |
| flashing | 13/40 | 32% | 1.56x |

### corrosion on flashing  — 38 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| flashing | 36/38 | 95% | 4.54x |
| dumpster | 14/38 | 37% | 4.50x |
| reset | 16/38 | 42% | 3.55x |
| ridge | 18/38 | 47% | 2.94x |
| membrane | 14/38 | 37% | 2.85x |
| drywall | 16/38 | 42% | 2.46x |
| paint | 20/38 | 53% | 1.90x |
| insulation | 25/38 | 66% | 1.86x |
| seal | 19/38 | 50% | 1.57x |

### settlement on asphalt shingle  — 38 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 15/38 | 40% | 5.54x |
| downspout | 13/38 | 34% | 3.24x |
| reset | 13/38 | 34% | 2.88x |
| gutter | 14/38 | 37% | 2.69x |
| felt | 17/38 | 45% | 2.49x |
| flashing | 16/38 | 42% | 2.02x |
| seal | 20/38 | 53% | 1.65x |
| paint | 17/38 | 45% | 1.61x |

### tear on asphalt shingle  — 38 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| gutter | 17/38 | 45% | 3.26x |
| reset | 14/38 | 37% | 3.10x |
| felt | 19/38 | 50% | 2.79x |
| flashing | 20/38 | 53% | 2.52x |
| ridge | 15/38 | 40% | 2.45x |
| paint | 21/38 | 55% | 1.99x |
| mitigation | 15/38 | 40% | 1.66x |

### tear on flashing  — 38 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 17/38 | 45% | 5.47x |
| flashing | 37/38 | 97% | 4.67x |
| reset | 19/38 | 50% | 4.21x |
| ridge | 20/38 | 53% | 3.27x |
| membrane | 16/38 | 42% | 3.26x |
| drywall | 20/38 | 53% | 3.07x |
| paint | 23/38 | 60% | 2.18x |
| insulation | 23/38 | 60% | 1.71x |
| seal | 20/38 | 53% | 1.65x |

### ponding on flashing  — 37 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| flashing | 36/37 | 97% | 4.67x |
| dumpster | 14/37 | 38% | 4.63x |
| reset | 15/37 | 40% | 3.41x |
| ridge | 17/37 | 46% | 2.85x |
| drywall | 17/37 | 46% | 2.68x |
| insulation | 25/37 | 68% | 1.91x |
| paint | 19/37 | 51% | 1.85x |
| seal | 20/37 | 54% | 1.69x |

### corrosion on asphalt shingle  — 37 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 15/37 | 40% | 5.69x |
| downspout | 14/37 | 38% | 3.59x |
| reset | 14/37 | 38% | 3.19x |
| gutter | 16/37 | 43% | 3.15x |
| felt | 18/37 | 49% | 2.71x |
| flashing | 20/37 | 54% | 2.59x |
| seal | 23/37 | 62% | 1.95x |
| paint | 20/37 | 54% | 1.95x |

### hail on asphalt shingle  — 35 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drip edge | 16/35 | 46% | 6.42x |
| fascia | 12/35 | 34% | 4.33x |
| overhead and profit | 13/35 | 37% | 3.06x |
| gutter | 14/35 | 40% | 2.92x |
| ridge | 15/35 | 43% | 2.66x |
| felt | 15/35 | 43% | 2.39x |
| flashing | 16/35 | 46% | 2.19x |
| seal | 20/35 | 57% | 1.79x |
| paint | 16/35 | 46% | 1.65x |

### tear on concrete  — 35 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 13/35 | 37% | 3.13x |
| paint | 25/35 | 71% | 2.58x |
| felt | 15/35 | 43% | 2.39x |
| drywall | 14/35 | 40% | 2.33x |
| mitigation | 16/35 | 46% | 1.93x |
| flashing | 14/35 | 40% | 1.92x |
| seal | 21/35 | 60% | 1.88x |
| containment | 15/35 | 43% | 1.67x |
| insulation | 19/35 | 54% | 1.54x |

### hail on flashing  — 34 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 14/34 | 41% | 5.03x |
| soffit | 13/34 | 38% | 5.00x |
| flashing | 30/34 | 88% | 4.23x |
| reset | 14/34 | 41% | 3.47x |
| ridge | 15/34 | 44% | 2.74x |
| drywall | 15/34 | 44% | 2.57x |
| paint | 17/34 | 50% | 1.80x |
| insulation | 21/34 | 62% | 1.75x |
| seal | 17/34 | 50% | 1.57x |

### settlement on drywall  — 34 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 27/34 | 79% | 4.63x |
| reset | 16/34 | 47% | 3.96x |
| paint | 24/34 | 71% | 2.55x |
| felt | 14/34 | 41% | 2.29x |
| seal | 23/34 | 68% | 2.12x |
| flashing | 15/34 | 44% | 2.12x |
| insulation | 22/34 | 65% | 1.83x |

### mold on concrete  — 34 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 12/34 | 35% | 2.97x |
| membrane | 13/34 | 38% | 2.96x |
| paint | 24/34 | 71% | 2.55x |
| drywall | 13/34 | 38% | 2.23x |
| flashing | 15/34 | 44% | 2.12x |
| mitigation | 17/34 | 50% | 2.11x |
| containment | 17/34 | 50% | 1.95x |
| seal | 21/34 | 62% | 1.93x |
| insulation | 21/34 | 62% | 1.75x |

### settlement on flashing  — 32 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 13/32 | 41% | 4.97x |
| flashing | 30/32 | 94% | 4.50x |
| reset | 14/32 | 44% | 3.68x |
| drywall | 17/32 | 53% | 3.10x |
| ridge | 14/32 | 44% | 2.72x |
| insulation | 23/32 | 72% | 2.03x |
| paint | 15/32 | 47% | 1.69x |
| seal | 17/32 | 53% | 1.66x |

### impact on membrane  — 31 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 27/31 | 87% | 6.74x |
| flashing | 18/31 | 58% | 2.79x |
| ridge | 10/31 | 32% | 2.00x |
| drywall | 10/31 | 32% | 1.88x |
| paint | 14/31 | 45% | 1.63x |
| insulation | 17/31 | 55% | 1.55x |

### ponding on drywall  — 31 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 26/31 | 84% | 4.89x |
| reset | 15/31 | 48% | 4.08x |
| flashing | 19/31 | 61% | 2.94x |
| felt | 15/31 | 48% | 2.70x |
| paint | 23/31 | 74% | 2.68x |
| ridge | 13/31 | 42% | 2.61x |
| seal | 21/31 | 68% | 2.12x |
| insulation | 20/31 | 64% | 1.82x |
| mitigation | 12/31 | 39% | 1.63x |

### tear on drywall  — 31 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 12/31 | 39% | 4.73x |
| drywall | 25/31 | 81% | 4.70x |
| reset | 17/31 | 55% | 4.62x |
| flashing | 20/31 | 64% | 3.10x |
| paint | 26/31 | 84% | 3.03x |
| felt | 16/31 | 52% | 2.88x |
| ridge | 13/31 | 42% | 2.61x |
| seal | 21/31 | 68% | 2.12x |
| insulation | 22/31 | 71% | 2.01x |

### impact on tpo  — 30 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 8/30 | 27% | 3.26x |
| reset | 9/30 | 30% | 2.53x |
| gutter | 9/30 | 30% | 2.19x |
| paint | 17/30 | 57% | 2.05x |
| drywall | 9/30 | 30% | 1.75x |
| insulation | 17/30 | 57% | 1.60x |
| mitigation | 11/30 | 37% | 1.54x |

### water on membrane  — 30 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 26/30 | 87% | 6.70x |
| flashing | 17/30 | 57% | 2.72x |
| ridge | 10/30 | 33% | 2.07x |
| drywall | 10/30 | 33% | 1.94x |
| paint | 14/30 | 47% | 1.68x |
| insulation | 17/30 | 57% | 1.60x |
| mitigation | 11/30 | 37% | 1.54x |

### mold on asphalt shingle  — 30 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| downspout | 11/30 | 37% | 3.47x |
| gutter | 13/30 | 43% | 3.16x |
| felt | 14/30 | 47% | 2.60x |
| drywall | 12/30 | 40% | 2.33x |
| flashing | 14/30 | 47% | 2.24x |
| paint | 18/30 | 60% | 2.17x |
| mitigation | 12/30 | 40% | 1.68x |
| seal | 16/30 | 53% | 1.67x |

### fire on tpo  — 29 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 8/29 | 28% | 3.37x |
| reset | 9/29 | 31% | 2.61x |
| gutter | 9/29 | 31% | 2.26x |
| paint | 17/29 | 59% | 2.12x |
| drywall | 9/29 | 31% | 1.81x |
| mitigation | 11/29 | 38% | 1.60x |
| insulation | 16/29 | 55% | 1.56x |
| seal | 14/29 | 48% | 1.51x |

### corrosion on drywall  — 29 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 24/29 | 83% | 4.83x |
| reset | 14/29 | 48% | 4.07x |
| paint | 24/29 | 83% | 2.99x |
| flashing | 17/29 | 59% | 2.81x |
| ridge | 13/29 | 45% | 2.79x |
| felt | 14/29 | 48% | 2.69x |
| seal | 20/29 | 69% | 2.16x |
| insulation | 20/29 | 69% | 1.95x |
| containment | 13/29 | 45% | 1.75x |

### mold on drywall  — 29 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 24/29 | 83% | 4.83x |
| reset | 14/29 | 48% | 4.07x |
| felt | 15/29 | 52% | 2.88x |
| paint | 23/29 | 79% | 2.86x |
| flashing | 17/29 | 59% | 2.81x |
| ridge | 12/29 | 41% | 2.57x |
| seal | 20/29 | 69% | 2.16x |
| insulation | 21/29 | 72% | 2.05x |

### mold on flashing  — 29 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| flashing | 28/29 | 97% | 4.63x |
| reset | 14/29 | 48% | 4.07x |
| drywall | 16/29 | 55% | 3.22x |
| ridge | 15/29 | 52% | 3.21x |
| gutter | 12/29 | 41% | 3.02x |
| insulation | 22/29 | 76% | 2.15x |
| paint | 17/29 | 59% | 2.12x |
| seal | 18/29 | 62% | 1.94x |
| containment | 12/29 | 41% | 1.62x |

### crack on concrete  — 29 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| decking | 10/29 | 34% | 3.84x |
| membrane | 11/29 | 38% | 2.93x |
| paint | 20/29 | 69% | 2.49x |
| drywall | 11/29 | 38% | 2.21x |
| flashing | 13/29 | 45% | 2.15x |
| mitigation | 14/29 | 48% | 2.03x |
| containment | 15/29 | 52% | 2.02x |
| seal | 15/29 | 52% | 1.62x |
| insulation | 16/29 | 55% | 1.56x |

### crack on flashing  — 29 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 12/29 | 41% | 5.06x |
| flashing | 26/29 | 90% | 4.30x |
| reset | 12/29 | 41% | 3.49x |
| drywall | 15/29 | 52% | 3.02x |
| membrane | 11/29 | 38% | 2.93x |
| ridge | 12/29 | 41% | 2.57x |
| paint | 17/29 | 59% | 2.12x |
| insulation | 19/29 | 66% | 1.85x |
| seal | 15/29 | 52% | 1.62x |

### wind on membrane  — 28 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 25/28 | 89% | 6.91x |
| flashing | 18/28 | 64% | 3.08x |
| gutter | 10/28 | 36% | 2.60x |
| drywall | 11/28 | 39% | 2.29x |
| paint | 13/28 | 46% | 1.68x |
| insulation | 15/28 | 54% | 1.52x |
| mitigation | 10/28 | 36% | 1.50x |

### fire on membrane  — 28 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 24/28 | 86% | 6.63x |
| flashing | 15/28 | 54% | 2.57x |
| drywall | 11/28 | 39% | 2.29x |
| ridge | 10/28 | 36% | 2.22x |
| felt | 10/28 | 36% | 1.99x |
| paint | 15/28 | 54% | 1.93x |
| insulation | 17/28 | 61% | 1.72x |
| mitigation | 11/28 | 39% | 1.65x |

### rot decay on tpo  — 28 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 8/28 | 29% | 3.49x |
| reset | 9/28 | 32% | 2.71x |
| gutter | 9/28 | 32% | 2.34x |
| paint | 17/28 | 61% | 2.19x |
| drywall | 9/28 | 32% | 1.87x |
| insulation | 17/28 | 61% | 1.72x |
| mitigation | 11/28 | 39% | 1.65x |
| flashing | 9/28 | 32% | 1.54x |

### rot decay on membrane  — 28 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 24/28 | 86% | 6.63x |
| flashing | 17/28 | 61% | 2.91x |
| ridge | 10/28 | 36% | 2.22x |
| drywall | 10/28 | 36% | 2.08x |
| felt | 10/28 | 36% | 1.99x |
| paint | 15/28 | 54% | 1.93x |
| insulation | 17/28 | 61% | 1.72x |
| mitigation | 11/28 | 39% | 1.65x |

### settlement on tpo  — 28 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 8/28 | 29% | 3.49x |
| reset | 8/28 | 29% | 2.41x |
| gutter | 8/28 | 29% | 2.08x |
| paint | 16/28 | 57% | 2.06x |
| drywall | 9/28 | 32% | 1.87x |
| insulation | 15/28 | 54% | 1.52x |
| mitigation | 10/28 | 36% | 1.50x |

### crack on drywall  — 28 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| drywall | 23/28 | 82% | 4.79x |
| decking | 11/28 | 39% | 4.38x |
| reset | 12/28 | 43% | 3.61x |
| paint | 21/28 | 75% | 2.71x |
| flashing | 14/28 | 50% | 2.40x |
| felt | 12/28 | 43% | 2.39x |
| seal | 17/28 | 61% | 1.90x |
| mitigation | 12/28 | 43% | 1.80x |
| insulation | 17/28 | 61% | 1.72x |

### water on tpo  — 27 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 8/27 | 30% | 3.62x |
| reset | 9/27 | 33% | 2.81x |
| gutter | 9/27 | 33% | 2.43x |
| paint | 17/27 | 63% | 2.27x |
| drywall | 9/27 | 33% | 1.94x |
| insulation | 17/27 | 63% | 1.78x |
| flashing | 9/27 | 33% | 1.60x |
| seal | 13/27 | 48% | 1.51x |

### impact on stucco  — 26 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 11/26 | 42% | 3.27x |
| reset | 10/26 | 38% | 3.24x |
| flashing | 15/26 | 58% | 2.77x |
| drywall | 12/26 | 46% | 2.69x |
| paint | 16/26 | 62% | 2.22x |
| felt | 10/26 | 38% | 2.14x |
| insulation | 17/26 | 65% | 1.85x |
| mitigation | 11/26 | 42% | 1.78x |
| seal | 13/26 | 50% | 1.57x |

### wind on tpo  — 26 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 8/26 | 31% | 3.76x |
| reset | 9/26 | 35% | 2.92x |
| gutter | 9/26 | 35% | 2.52x |
| paint | 17/26 | 65% | 2.36x |
| drywall | 9/26 | 35% | 2.02x |
| insulation | 16/26 | 62% | 1.74x |
| flashing | 9/26 | 35% | 1.66x |
| mitigation | 10/26 | 38% | 1.62x |

### ponding on tpo  — 26 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 8/26 | 31% | 3.76x |
| reset | 9/26 | 35% | 2.92x |
| gutter | 9/26 | 35% | 2.52x |
| paint | 15/26 | 58% | 2.08x |
| drywall | 9/26 | 35% | 2.02x |
| flashing | 9/26 | 35% | 1.66x |
| insulation | 15/26 | 58% | 1.63x |
| mitigation | 10/26 | 38% | 1.62x |
| seal | 13/26 | 50% | 1.57x |

### corrosion on tpo  — 26 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 8/26 | 31% | 2.59x |
| gutter | 9/26 | 35% | 2.52x |
| paint | 16/26 | 62% | 2.22x |
| drywall | 8/26 | 31% | 1.79x |
| mitigation | 10/26 | 38% | 1.62x |
| insulation | 14/26 | 54% | 1.52x |

### hail on drywall  — 25 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 11/25 | 44% | 5.38x |
| drywall | 21/25 | 84% | 4.90x |
| reset | 14/25 | 56% | 4.72x |
| ridge | 12/25 | 48% | 2.98x |
| paint | 20/25 | 80% | 2.89x |
| flashing | 13/25 | 52% | 2.49x |
| seal | 17/25 | 68% | 2.13x |
| insulation | 18/25 | 72% | 2.04x |

### hail on concrete  — 25 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 9/25 | 36% | 3.03x |
| membrane | 9/25 | 36% | 2.78x |
| paint | 18/25 | 72% | 2.60x |
| ridge | 10/25 | 40% | 2.49x |
| flashing | 11/25 | 44% | 2.11x |
| containment | 13/25 | 52% | 2.03x |
| mitigation | 12/25 | 48% | 2.02x |
| seal | 14/25 | 56% | 1.75x |
| insulation | 15/25 | 60% | 1.70x |

### water on stucco  — 25 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 11/25 | 44% | 3.40x |
| reset | 10/25 | 40% | 3.37x |
| flashing | 15/25 | 60% | 2.88x |
| drywall | 11/25 | 44% | 2.57x |
| felt | 10/25 | 40% | 2.23x |
| paint | 15/25 | 60% | 2.17x |
| insulation | 17/25 | 68% | 1.92x |
| mitigation | 11/25 | 44% | 1.85x |
| seal | 12/25 | 48% | 1.50x |

### rot decay on stucco  — 25 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 11/25 | 44% | 3.40x |
| reset | 10/25 | 40% | 3.37x |
| drywall | 12/25 | 48% | 2.80x |
| flashing | 14/25 | 56% | 2.69x |
| felt | 11/25 | 44% | 2.45x |
| paint | 16/25 | 64% | 2.31x |
| mitigation | 11/25 | 44% | 1.85x |
| seal | 14/25 | 56% | 1.75x |
| insulation | 15/25 | 60% | 1.70x |

### crack on asphalt shingle  — 25 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| fascia | 10/25 | 40% | 5.05x |
| downspout | 10/25 | 40% | 3.79x |
| felt | 14/25 | 56% | 3.12x |
| drywall | 12/25 | 48% | 2.80x |
| ridge | 11/25 | 44% | 2.73x |
| flashing | 14/25 | 56% | 2.69x |
| paint | 15/25 | 60% | 2.17x |
| seal | 13/25 | 52% | 1.63x |

### wind on stucco  — 24 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 12/24 | 50% | 3.87x |
| reset | 11/24 | 46% | 3.86x |
| drywall | 13/24 | 54% | 3.16x |
| gutter | 10/24 | 42% | 3.04x |
| flashing | 14/24 | 58% | 2.80x |
| paint | 16/24 | 67% | 2.41x |
| felt | 10/24 | 42% | 2.32x |
| seal | 14/24 | 58% | 1.83x |
| insulation | 15/24 | 62% | 1.77x |

### fire on stucco  — 24 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 10/24 | 42% | 3.51x |
| membrane | 10/24 | 42% | 3.22x |
| drywall | 13/24 | 54% | 3.16x |
| flashing | 14/24 | 58% | 2.80x |
| felt | 11/24 | 46% | 2.55x |
| paint | 16/24 | 67% | 2.41x |
| insulation | 16/24 | 67% | 1.89x |
| seal | 14/24 | 58% | 1.83x |
| mitigation | 10/24 | 42% | 1.75x |

### hail on membrane  — 23 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 20/23 | 87% | 6.73x |
| flashing | 14/23 | 61% | 2.92x |
| drywall | 9/23 | 39% | 2.28x |
| ridge | 8/23 | 35% | 2.16x |
| mitigation | 9/23 | 39% | 1.65x |
| insulation | 13/23 | 56% | 1.60x |
| paint | 10/23 | 44% | 1.57x |
| containment | 9/23 | 39% | 1.53x |

### ponding on membrane  — 22 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 18/22 | 82% | 6.33x |
| reset | 8/22 | 36% | 3.06x |
| flashing | 14/22 | 64% | 3.05x |
| ridge | 9/22 | 41% | 2.54x |
| paint | 13/22 | 59% | 2.13x |
| mitigation | 10/22 | 46% | 1.91x |
| insulation | 14/22 | 64% | 1.80x |
| seal | 12/22 | 54% | 1.71x |
| containment | 9/22 | 41% | 1.60x |

### ponding on stucco  — 22 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 9/22 | 41% | 3.16x |
| flashing | 13/22 | 59% | 2.83x |
| drywall | 9/22 | 41% | 2.39x |
| paint | 14/22 | 64% | 2.30x |
| felt | 9/22 | 41% | 2.28x |
| mitigation | 10/22 | 46% | 1.91x |
| insulation | 14/22 | 64% | 1.80x |
| containment | 10/22 | 46% | 1.78x |
| seal | 11/22 | 50% | 1.57x |

### crack on membrane  — 22 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 18/22 | 82% | 6.33x |
| decking | 8/22 | 36% | 4.05x |
| flashing | 14/22 | 64% | 3.05x |
| gutter | 8/22 | 36% | 2.65x |
| drywall | 9/22 | 41% | 2.39x |
| paint | 11/22 | 50% | 1.80x |
| mitigation | 9/22 | 41% | 1.72x |
| insulation | 12/22 | 54% | 1.54x |

### tear on tpo  — 21 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 9/21 | 43% | 3.61x |
| gutter | 8/21 | 38% | 2.78x |
| paint | 15/21 | 71% | 2.58x |
| drywall | 9/21 | 43% | 2.50x |
| flashing | 9/21 | 43% | 2.06x |
| insulation | 14/21 | 67% | 1.89x |
| mitigation | 8/21 | 38% | 1.60x |

### hail on tpo  — 20 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 7/20 | 35% | 4.28x |
| reset | 8/20 | 40% | 3.37x |
| downspout | 7/20 | 35% | 3.32x |
| gutter | 8/20 | 40% | 2.92x |
| membrane | 7/20 | 35% | 2.71x |
| paint | 14/20 | 70% | 2.53x |
| flashing | 8/20 | 40% | 1.92x |
| insulation | 13/20 | 65% | 1.84x |

### corrosion on membrane  — 20 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 17/20 | 85% | 6.57x |
| flashing | 13/20 | 65% | 3.12x |
| gutter | 8/20 | 40% | 2.92x |
| felt | 8/20 | 40% | 2.23x |
| paint | 11/20 | 55% | 1.99x |
| containment | 10/20 | 50% | 1.95x |
| mitigation | 9/20 | 45% | 1.90x |
| insulation | 11/20 | 55% | 1.56x |

### settlement on stucco  — 20 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 7/20 | 35% | 2.95x |
| drywall | 10/20 | 50% | 2.92x |
| felt | 9/20 | 45% | 2.51x |
| flashing | 10/20 | 50% | 2.40x |
| paint | 12/20 | 60% | 2.17x |
| mitigation | 9/20 | 45% | 1.90x |
| seal | 11/20 | 55% | 1.72x |
| insulation | 12/20 | 60% | 1.70x |
| containment | 8/20 | 40% | 1.56x |

### tear on membrane  — 20 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 17/20 | 85% | 6.57x |
| reset | 9/20 | 45% | 3.79x |
| flashing | 15/20 | 75% | 3.60x |
| gutter | 9/20 | 45% | 3.28x |
| felt | 9/20 | 45% | 2.51x |
| paint | 12/20 | 60% | 2.17x |
| mitigation | 9/20 | 45% | 1.90x |
| seal | 10/20 | 50% | 1.57x |

### settlement on membrane  — 18 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 15/18 | 83% | 6.45x |
| decking | 7/18 | 39% | 4.33x |
| drywall | 8/18 | 44% | 2.59x |
| flashing | 9/18 | 50% | 2.40x |
| paint | 10/18 | 56% | 2.01x |
| mitigation | 8/18 | 44% | 1.87x |
| containment | 8/18 | 44% | 1.74x |
| insulation | 11/18 | 61% | 1.73x |
| seal | 9/18 | 50% | 1.57x |

### tear on stucco  — 18 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| reset | 9/18 | 50% | 4.21x |
| membrane | 8/18 | 44% | 3.44x |
| gutter | 8/18 | 44% | 3.24x |
| felt | 9/18 | 50% | 2.79x |
| flashing | 10/18 | 56% | 2.67x |
| paint | 13/18 | 72% | 2.61x |
| containment | 9/18 | 50% | 1.95x |
| insulation | 10/18 | 56% | 1.57x |
| seal | 9/18 | 50% | 1.57x |

### mold on tpo  — 17 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 7/17 | 41% | 5.03x |
| downspout | 7/17 | 41% | 3.90x |
| reset | 7/17 | 41% | 3.47x |
| gutter | 8/17 | 47% | 3.43x |
| membrane | 7/17 | 41% | 3.18x |
| paint | 13/17 | 76% | 2.76x |
| drywall | 7/17 | 41% | 2.40x |
| insulation | 12/17 | 71% | 2.00x |
| seal | 10/17 | 59% | 1.84x |

### corrosion on stucco  — 16 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 7/16 | 44% | 3.38x |
| reset | 6/16 | 38% | 3.16x |
| flashing | 10/16 | 62% | 3.00x |
| drywall | 8/16 | 50% | 2.92x |
| paint | 11/16 | 69% | 2.48x |
| containment | 10/16 | 62% | 2.44x |
| mitigation | 9/16 | 56% | 2.37x |
| insulation | 11/16 | 69% | 1.94x |
| seal | 9/16 | 56% | 1.76x |

### mold on membrane  — 15 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 13/15 | 87% | 6.70x |
| reset | 8/15 | 53% | 4.49x |
| flashing | 10/15 | 67% | 3.20x |
| drywall | 8/15 | 53% | 3.11x |
| paint | 12/15 | 80% | 2.89x |
| mitigation | 10/15 | 67% | 2.81x |
| containment | 9/15 | 60% | 2.34x |
| insulation | 11/15 | 73% | 2.07x |
| seal | 8/15 | 53% | 1.67x |

### crack on stucco  — 15 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| decking | 6/15 | 40% | 4.46x |
| membrane | 7/15 | 47% | 3.61x |
| drywall | 7/15 | 47% | 2.72x |
| flashing | 7/15 | 47% | 2.24x |
| felt | 6/15 | 40% | 2.23x |
| paint | 9/15 | 60% | 2.17x |
| containment | 8/15 | 53% | 2.08x |
| insulation | 10/15 | 67% | 1.89x |

### mold on stucco  — 14 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 7/14 | 50% | 3.87x |
| reset | 6/14 | 43% | 3.61x |
| flashing | 8/14 | 57% | 2.74x |
| paint | 9/14 | 64% | 2.32x |
| containment | 8/14 | 57% | 2.23x |
| mitigation | 7/14 | 50% | 2.11x |
| drywall | 5/14 | 36% | 2.08x |
| insulation | 9/14 | 64% | 1.82x |

### crack on tpo  — 14 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| dumpster | 6/14 | 43% | 5.24x |
| reset | 6/14 | 43% | 3.61x |
| membrane | 6/14 | 43% | 3.31x |
| drywall | 7/14 | 50% | 2.92x |
| paint | 9/14 | 64% | 2.32x |
| flashing | 6/14 | 43% | 2.06x |
| insulation | 9/14 | 64% | 1.82x |
| mitigation | 6/14 | 43% | 1.80x |
| seal | 7/14 | 50% | 1.57x |

### hail on stucco  — 13 cases

| Scope line-item | Cases | % of group | Lift vs baseline |
|---|---:|---:|---:|
| membrane | 7/13 | 54% | 4.16x |
| reset | 5/13 | 38% | 3.24x |
| containment | 8/13 | 62% | 2.40x |
| paint | 8/13 | 62% | 2.22x |
| flashing | 6/13 | 46% | 2.21x |
| mitigation | 6/13 | 46% | 1.94x |
| insulation | 8/13 | 62% | 1.74x |
| seal | 7/13 | 54% | 1.69x |

## Damage type — broader scope tendencies

### fire — 261 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| overhead and profit | 41/261 | 16% | 1.29x |

### wind — 192 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| overhead and profit | 35/192 | 18% | 1.50x |
| membrane | 37/192 | 19% | 1.49x |
| gutter | 39/192 | 20% | 1.48x |
| drywall | 45/192 | 23% | 1.37x |
| flashing | 54/192 | 28% | 1.35x |
| paint | 71/192 | 37% | 1.33x |
| ridge | 41/192 | 21% | 1.33x |
| seal | 81/192 | 42% | 1.32x |

### settlement — 183 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| overhead and profit | 29/183 | 16% | 1.31x |

### corrosion — 167 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| downspout | 27/167 | 16% | 1.53x |
| overhead and profit | 29/167 | 17% | 1.43x |
| containment | 59/167 | 35% | 1.38x |
| mitigation | 52/167 | 31% | 1.31x |
| gutter | 30/167 | 18% | 1.31x |
| paint | 59/167 | 35% | 1.28x |

### tear — 132 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| gutter | 30/132 | 23% | 1.66x |
| reset | 25/132 | 19% | 1.60x |
| flashing | 43/132 | 33% | 1.56x |
| overhead and profit | 25/132 | 19% | 1.56x |
| paint | 56/132 | 42% | 1.53x |
| drywall | 33/132 | 25% | 1.46x |
| containment | 48/132 | 36% | 1.42x |
| felt | 33/132 | 25% | 1.39x |
| mitigation | 43/132 | 33% | 1.37x |
| seal | 53/132 | 40% | 1.26x |

### hail — 125 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| overhead and profit | 26/125 | 21% | 1.71x |
| membrane | 23/125 | 18% | 1.42x |
| gutter | 23/125 | 18% | 1.34x |
| flashing | 34/125 | 27% | 1.30x |
| ridge | 26/125 | 21% | 1.29x |
| containment | 41/125 | 33% | 1.28x |
| paint | 44/125 | 35% | 1.27x |

### mold — 108 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| containment | 48/108 | 44% | 1.74x |
| overhead and profit | 21/108 | 19% | 1.60x |
| reset | 20/108 | 18% | 1.56x |
| paint | 45/108 | 42% | 1.50x |
| gutter | 22/108 | 20% | 1.48x |
| drywall | 26/108 | 24% | 1.40x |
| mitigation | 35/108 | 32% | 1.36x |
| insulation | 51/108 | 47% | 1.34x |
| flashing | 29/108 | 27% | 1.29x |
| ridge | 22/108 | 20% | 1.27x |

### crack — 106 cases

| Scope line-item | Cases | % | Lift |
|---|---:|---:|---:|
| decking | 19/106 | 18% | 2.00x |
| containment | 42/106 | 40% | 1.55x |
| paint | 44/106 | 42% | 1.50x |
| drywall | 27/106 | 26% | 1.49x |
| membrane | 20/106 | 19% | 1.46x |
| gutter | 20/106 | 19% | 1.38x |
| flashing | 30/106 | 28% | 1.36x |

## Companion data
- `photo_scope_case_links.jsonl` — per-case join: photo damage/material profile + photo count + that case's estimate scope terms + denial grounds + mapped playbooks (478 cases).
- `damage_to_scope_map.jsonl` — the full aggregate (12 damage groups + 144 damage x material groups), all scope terms with support + lift, before the display filters above.