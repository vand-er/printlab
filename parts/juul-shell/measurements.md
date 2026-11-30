# JUUL shell: measurements

Every number `model.py` rests on, where it came from, and how far to trust it.

| Measurement | Value | Source | Confidence |
|---|---|---|---|
| Internals width | 13.71 mm | Calipers | High |
| Internals thickness | 5.60 mm | Calipers | High |
| Rubber seal atop internals, width | 14.0 mm | Calipers, "I think" | Medium: soft part, hard to measure |
| Rubber seal atop internals, thickness | 6.0 mm | Calipers, "about" | Medium |
| Pod width (inserted part) | 13.6 mm | Calipers | High |
| Pod thickness (inserted part) | 5.5 mm | Calipers | High |
| Battery length | 80.82 mm | User measured | High for this unit; retail figures vary (80.5 to 87.2) |
| Stock JUUL width | 15.1 mm | [Vaping360](https://vaping360.com/reviews/juul-vapor-review/), [Reyvape](https://reyvape.com/how-to-spot-a-original-juul-and-fake-juul-pods/) | High; no longer used |
| Bump centre below top | 10 mm | User measured | Medium |
| Bump diameter | 2 mm | User measured | Medium |
| Bump height | 0.5 mm | Print 1 clicked; print 2's 0.1 mm did not | Medium |
| V notch | 5 mm slope at 45°, 5 mm flat, 5 mm slope | User's sketch | Medium |
| Thin (0.4 mm) section length | 5 mm | User: top down to the notch's flat bottom | High: user's choice |
| Seal top below rim | 15.2 mm | Patent US10709173B2, stated (`docs/research/juul-internal-dimensions.md`) | High |
| Pod insertion depth | 14.7 mm | Same patent, inferred | Medium-high |
| Seal height | 3 to 3.5 mm | Same patent, scaled | Low-medium |
| Charging cradle floor | 15.1 × 6.9 mm, 2.5 to 3.7 deep | Dock patent RE47994, scaled | Medium; depth low |
| Stock pod catch below rim | 11.4 to 11.7 mm | Same patent; differs from the 10 mm bump, which clicks | Medium |

## Model choices

- Inside 14.2 × 6.2 mm: the largest of the fit strip's three sizes fit best.
- Bump tips 13.2 mm apart: 0.5 mm bumps, 0.2 mm into a 13.6 mm pod per side.
- Seal band 13.9 × 5.9 mm, 15 to 20 mm below the rim: 0.05 mm squeeze per side holds the internals (stock has no ledge) and seals the air path from the electronics.
- Bottom 4 mm is 15.0 × 6.8 mm outside, 13.8 × 5.7 inside, to sit in the charging cradle.
- No fillet at the bump base: it meets the wall at 127°, and a printable fillet would change the click.
- Filament: OVERTURE High Speed PETG, Transparent.

## Print results

1. 15.2 × 7.2 mm inside, 2 mm walls, 0.5 mm bumps (`fastclear`): internals loose, bumps held the pod well.
2. 14.4 × 6.3 mm inside, 1.2 mm walls tapering to 0.4 mm, 0.1 mm bumps: internals still loose; pod does not click. A 0.1 mm bump is too small to print.
3. Fit strip, insides 13.8 × 5.8, 14.0 × 6.0, 14.2 × 6.2 mm, 0.5 mm bumps: 14.2 × 6.2 best.
