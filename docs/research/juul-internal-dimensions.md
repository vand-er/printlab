# JUUL (original) dimensions for a replacement shell

For `parts/juul-shell/`. Every figure here comes from a document, so nobody needs to measure the device.

**How each figure was obtained**
- **[Stated]**: printed as a number in the source.
- **[Scaled]**: measured in pixels on a drawing or photo, against a named reference, by script.
- **[Inferred]**: reasoned from other figures.

## Sources and how far to trust their drawings

- **FDA**, [TPL review of JUUL PMTAs, July 2025](https://www.accessdata.fda.gov/static/searchtobacco/7-10-25/Juul-TPL-Rev-Multiple-STNs.pdf), Appendix B, p. 91. The PDF was converted to text and read. No separate engineering review is public.
- **[US10709173B2](https://patents.google.com/patent/US10709173B2/en)**, JUUL Labs. The text and the [full PDF](https://patentimages.storage.googleapis.com/46/4a/b2/7b3f7d42109bf8/US10709173.pdf) were read.
  - FIG. 26A (pod section, sheet 17) and FIG. 27B (device section, sheet 18) carry dimensions in mm.
  - **FIG. 27B is drawn to scale and matches production.** At the scale its own 13.55 mm dimension sets, the drawn rim-to-bottom length is 81.2 mm, against FDA's 80.69 mm (0.6 % off). Its outside width scales to 15.0 mm, against 15.1 mm retail. It also shows the V notch and the side hole of the production shell.
  - All scaling below uses 30.09 px/mm, which sets the drawn length to FDA's 80.69 mm.
- **[USRE47994E](https://patents.google.com/patent/USRE47994E1/en)** (reissue of D744,419; priority 2014-08-11; Pax Labs, later JUUL Labs). This is the design patent for the original USB charging dock.
  - It has no dimensions.
  - It is scaled against its own USB-A plug, drawn dashed. The plug is 12.0 × 4.5 mm by the USB 2.0 standard (from memory, not fetched).
  - The drawn plug's two sides check each other: scaled with the 12.0 mm width, its thickness comes out 4.44 mm.
- **[iFixit JUUL teardown](https://www.ifixit.com/Teardown/Juul+Teardown/115957)**: one step, two 1600 × 1200 photos.
  - Scale: the plastic case's width, 179 px = 13.71 mm (the user's caliper figure for the internals), gives 13.06 px/mm.
  - Taking FDA's 80.69 mm length for the shell gives 13.10 px/mm, which agrees.
  - Perspective makes this good to about ±5 %.
- **Retail**:
  - Vaping360 review: 87.2 mm long, 94.8 mm with pod, 15.1 mm wide. Read through search snippets; the site returned 403.
  - Element Vape: 80.5 × 15 × 7 mm (search snippet).

## 1. Pod insertion depth, and where the seal's top face sits

| Figure | Value | How | Confidence |
|---|---|---|---|
| Receptacle depth, rim to the tips of the device's contact pins | **13.55 mm** | Stated, FIG. 27B | High |
| Receptacle depth, patent claims | 13–14 mm deep (claim 29: "at least 10 mm deep"), 13–14 mm long, 4.5–5.5 mm wide | Stated | High |
| Contact-pin tips to the top face of the cap (the rubber top) | **1.65 mm** | Stated, FIG. 27B | High |
| **Seal top face below the rim** | **15.2 mm** (13.55 + 1.65; scales to 15.2) | Stated sum, checked by scaling | High |
| Pod base, bottom face to its shoulder | **14.70 mm** | Stated, FIG. 26A | High |
| **Pod insertion depth (rim to the pod's bottom face)** | **≈ 14.7 mm**: the shoulder sits on the rim, and the spring contacts ("pogo pins" in the patent) are pushed down about 1.15 mm | Inferred | Medium-high |
| Gap between the seated pod's bottom face and the seal | ≈ 0.5 mm (15.2 − 14.7) | Inferred | Medium |

Why 14.7 mm rather than 13.55 mm:
- With the shoulder on the rim, FDA's 80.69 mm plus the 14.1 mm of pod above the shoulder (section 5) gives 94.8 mm, exactly Vaping360's "94.8 mm including the pod".
- The pod's locking gap is at 3.34 mm above its bottom face (FIG. 26A, stated; the text says "approximately 3.3 mm"). With the pod bottom at 14.7 mm, the gap sits 11.36 mm below the rim. The device's detents 2706 sit **11.70 mm** below the rim (FIG. 27B, stated), which lands inside the gap.

**Conflict to note.** The detents sit at 11.7 mm, but `measurements.md` puts the bump centre at 10 mm, from the user's measurement. The patent also allows an optional second pod detent "between about 7 and 11 mm up from the bottom of the cartridge". Print 1 held the pod with bumps at 10 mm, so either the locking gap is tall or 10 mm also catches. If clicking is unreliable, try 11.4–11.7 mm.

Other stated figures:
- FIG. 26A: pod base width 13.80 mm; the contacts are recessed 0.33 mm into the pod's bottom face.
- FIG. 27B: a 0.25 mm dimension points at the receptacle wall. Its meaning is unclear; it may be a liner or a gap. The shell wall itself scales to 0.63 mm (see section 3).

## 2. Rubber seal height (along the axis)

| Figure | Value | How | Confidence |
|---|---|---|---|
| Thickness of the cap's top plate (top face down to the board it covers) | ≈ 1.8 mm | Scaled, FIG. 27B | Low-medium |
| Whole cap, top face down to the bottom of its skirt | **≈ 3–3.5 mm** | Scaled, FIG. 27B | Low-medium |
| End leg of the iFixit "rubber top" | ≈ 3 mm | Scaled from the iFixit photo, perspective | Low |

How the parts fit together:
- In FIG. 27B, the top of the internals is a hatched cap. Two contact pins stand through it, and a skirt laps over the plastic case.
- iFixit's "rubber top" is an L-shaped boot. One leg covers the end of the case; the other leg is a ring that fits a round hole in the case, round the microphone-style pressure sensor.
- **Conclusion:** the seal's band touching the shell wall is about 3 mm tall, starting 15.2 mm below the rim, so it runs to about 18–18.5 mm below the rim. No source states this.

## 3. Bottom of the internals, and how the stock shell holds them

| Figure | Value | How | Confidence |
|---|---|---|---|
| Internals' bottom face against the shell's bottom edge | **Flush** (within 0.1 mm in the drawing) | Scaled, FIG. 27B: the bottom line at the centreline is at 3387–3390 px, the shell at 3389–3392 px | Medium |
| Bottom end stack (magnet plus end plate) | ≈ 4.2 mm, all inside the shell | Scaled, FIG. 27B | Low-medium |
| Stock shell wall | **≈ 0.63 mm** | Scaled, FIG. 27B | Medium |
| Stock shell inside width | **≈ 13.7 mm** (matches the internals' 13.71 mm) | Scaled, FIG. 27B | Medium |
| Plastic case wall | ≈ 0.66 mm | Scaled, FIG. 27B | Low-medium |
| Stock shell inside thickness | ≈ 5.7 mm (7.00 − 2 × 0.65) | Inferred | Medium |
| Length check | case ≈ 64.0 mm (iFixit, scaled) plus a cap of about 1–1.5 mm fills the 65.5 mm from the seal top (15.2 mm) to the bottom, so the bottom comes out about flush | Inferred | Low-medium |

How the stock shell holds the internals:
- iFixit: "Slide the plastic case out of the metal housing by sliding the components towards the flat end." The flat end is the bottom, since the top carries the V notch.
- So there is **no lip, crimp or end cap at the bottom**.
- FIG. 27B and 28C show no ledge either, and no source mentions adhesive.
- **What the sources leave:** the internals are held only by a close fit between a 13.7 mm bore and 13.71 mm internals, plus the seal's squeeze. That is near zero clearance. Nothing stops them axially except friction (and possibly glue, which no source mentions) (inferred, medium).
- The detents are dimples pressed into the shell wall, "indentations that project into the mating region" (stated). They sit above the seal, so they locate the pod, not the internals.

## 4. Charging dock

**It is a cradle.**
- US10709173B2: "a cradle 61 for capturing the device body ... a magnet or a magnetic contact 62 (magnetic coupling) to securely hold the device body in place during charging" (stated).
- RE47994 FIG. 1 and FIG. 2 show a rounded rectangular pocket on top of the USB stick. It has a chamfered rim and two raised contacts on its floor.

The two FDA figures:
- **80.69 mm** is the length of the "JUUL Device" (the power unit, without a pod).
- **7.00 mm** is its depth, which is the thickness: "Applicant provided depth as an alternative for diameter given the product proportions" (FDA footnote 47).
- Both are whole-body figures, not figures for the bottom. FDA gives no width.
- The shell is a straight extrusion: FIG. 27B's walls are parallel to the bottom. So the bottom matches the whole body: 15.0–15.1 × 7.00 mm.

| Figure | Value | How | Confidence |
|---|---|---|---|
| Stock outside width | 15.1 mm (retail); 15.0 mm (scaled, FIG. 27B) | Stated and scaled | High |
| Stock outside thickness | 7.00 mm | Stated, FDA | High |
| **Cradle inside, at the floor (width × thickness)** | **≈ 15.1 × 6.9 mm** | Scaled, RE47994 FIG. 2, against the 12.0 mm USB plug | Medium |
| Cradle opening, at the top of the chamfered rim | ≈ 16.2 × 7.7 mm | Scaled, same | Medium |
| **Cradle depth** | **≈ 2.5–3.7 mm** (about 3 mm) | Scaled from the perspective view, FIG. 1, against the dock's 7.1 mm thickness | Low |
| Wall between the cradle and the dock's end | ≈ 0.7 mm | Scaled, FIG. 2 | Low-medium |
| Dock body | ≈ 19.5 long × 17.6 wide × 7.0–7.3 thick, plus the USB plug | Scaled, FIGS. 2, 3, 6 | Medium |

The design patent is the 2014 design; the production dock was not checked against it. Retail dock figures disagree with each other and were not used.

What this means for the shell: the bottom **3–4 mm** of the printed shell must be no larger than about **15.0 × 6.8 mm** outside, so it enters the cradle. Otherwise the internals' bottom must stand proud of the shell by at least the cradle depth. The current 17.4 × 9.4 mm body fits neither way.

## 5. Pod length

| Figure | Value | How | Confidence |
|---|---|---|---|
| **Pod total length** | **≈ 28.9 mm** | Scaled, FIG. 26A, against its own 14.70 mm dimension (14.69 px/mm) | Medium |
| Pod above its shoulder | ≈ 14.1 mm | Scaled, same | Medium |
| **Length showing above the device** | **≈ 14.1 mm** | Scaled, and confirmed by 94.8 − 80.69 = 14.1 mm (Vaping360 and FDA) | Medium-high |
| Vaping360's 87.2 mm for the body | Disagrees with FDA's 80.69 mm and the user's 80.82 mm; not used | — | — |

## Summary for `model.py`

- Rim to seal top face: 15.2 mm. The seal band runs from about 15.2 to 18.5 mm below the rim.
- Pod seats about 14.7 mm deep. Detents are at 11.7 mm per the patent; the user measured 10 mm.
- Stock shell inside ≈ 13.7 × 5.7 mm, wall ≈ 0.63 mm. The internals' bottom is flush with the shell's bottom edge, with no bottom retainer.
- Dock cradle ≈ 15.1 × 6.9 mm, about 3 mm deep.

## Open questions

- Cradle depth is the weakest figure, read from a perspective drawing. A cross-section or a CT scan of the dock would settle it.
- Whether the stock shell glues the internals: no source says so either way.
