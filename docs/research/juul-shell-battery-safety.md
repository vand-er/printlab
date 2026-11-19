# JUUL shell: battery, electrical and thermal hazards

Part: `parts/juul-shell/`. A printed PETG or ASA tube replaces the stock aluminium shell. The internals (cell, board, magnet, rubber top, all inside their own plastic case) slide in from the open bottom; the pod clicks into the open top; the device charges on its magnetic dock. Current model: 1.6 mm walls, tapering over 20 mm to 0.4 mm for the top 5 mm.

Companion to [`juul-shell-heat-claims.md`](juul-shell-heat-claims.md), which covers softening and pod heat. Corrections to that note are at the end.

## What the device is (primary data)

| Fact | Value | Source |
|---|---|---|
| Cell | Single integrated lithium-ion cell, 200 mAh (about 0.74 Wh at 3.7 V) | FDA [TPL review of JUUL PMTAs, July 2025](https://www.accessdata.fda.gov/static/searchtobacco/7-10-25/Juul-TPL-Rev-Multiple-STNs.pdf), Appendix B |
| Device size | 80.69 mm long, 7.00 mm deep | Same, Appendix B |
| Power | 6.5 W (OCR reads "6.SW") | Same, Appendix B |
| Coil temperature | Typically 261–289 °C, maximum 334 °C | Same, §3.2.1.3 |
| Construction | A plastic case slides out of the metal housing; magnet and rubber top come off the case; cell and IC board are joined and slide out together | [iFixit JUUL teardown](https://www.ifixit.com/Teardown/Juul+Teardown/115957) |
| Validation tested with the stock housing | Thermal shock, high temperature and humidity, charge/discharge cycling, vibration, **drop test**; charging temperature limits and a current cut-off are specified (values redacted) | FDA TPL, §3.2.1.1 and §3.2.1.5 |
| Use and storage range | 0–40 °C; "High or low temperatures may cause battery fluid leakage, thermal burns, battery explosion, or fire" | [JUUL2 (JST001) user manual](https://itsmanual.com/?p=157862). This is the JUUL2 leaflet; the original device's leaflet was not found. |
| Impacts | "Strong impacts have the potential to damage battery protections" | Same manual |
| Charging | SELV only, 5 V USB; disconnect if not full after 4 h | Same manual |

Whether the cell is a pouch or a cylinder, and its tab layout, is not stated in any primary source found. The iFixit teardown's text does not say.

## Does the aluminium shell do safety work?

| Job | Stock shell does it? | Lost with plastic? |
|---|---|---|
| Heat spreading | Yes, by physics: aluminium about 200 W/m·K vs PETG about 0.2 W/m·K. No source measures it on a JUUL. | Mostly. Heat from the cell during puffs and charging stays local, and the outside feels cooler than the cell is. |
| Crush and puncture | Yes. JUUL drop-tested the device with this housing (FDA TPL §3.2.1.5). | Partly; see below. JUUL's drop validation no longer applies. |
| Holding the internals | The plastic case is retained in the metal housing somehow (the teardown slides it out; the latch is not described). | **Yes, in the current model.** The cavity is a straight 14.2 × 6.2 mm bore from bottom to top, with no stop or detent for the internals. |
| Charging-contact alignment | Not directly. The contacts and magnet sit on the internals' own plastic case; the shell only locates that case. | Only through looser location: 0.25 mm play per side across the width and 0.30 mm across the depth (14.2 × 6.2 cavity on 13.71 × 5.60 internals). |
| Grounding and ESD | No evidence. The internals sit inside their own plastic case, so the shell is probably not part of any circuit. | Nothing found to lose. |
| Venting path | Not designed as one. HSE notes a metal vape casing "may enhance the effect of thermal runaways by confining flame, heat and gas" and can throw high-energy metal fragments ([HSE for OPSS, *Testing of Vape Batteries*, 2023](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1140377/testing-of-vape-batteries.pdf), §1). | A plastic tube throws no metal fragments and vents through its open ends, but it is fuel (see thermal runaway). |

### Crush stiffness, estimated

The stock wall is about 0.6–0.7 mm: (7.00 − 5.60) / 2 = 0.70 mm on depth, (15.1 − 13.71) / 2 = 0.70 mm on width, less some fit gap. A wall's bending stiffness per unit width scales with E·t³.

- Aluminium, E ≈ 69 GPa (handbook value for common alloys), t = 0.65 mm: 69 × 0.65³ ≈ 19
- Bambu PETG Basic, E = 1.46 GPa in X-Y and 1.12 GPa in Z ([Bambu PETG Basic TDS V2.0](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/580/product_id/2330)), t = 1.6 mm: 1.46 × 1.6³ ≈ 6

So the 1.6 mm body is about a third as stiff as the stock wall. Matching it would need about 2.3 mm of PETG. The 0.4 mm top section is about 1/200 as stiff, which matters only if any part of the cell or board sits there. Aluminium dents and absorbs energy; PETG breaks at 5.7 % elongation across layers (same TDS) and can split along a layer.

Why stiffness rather than strength: in ORNL indentation tests, pouch cells failed at the same indenter displacement whether or not protective plates were present; the plates lowered the force, not the deformation at failure ([Kalnaus et al., ORNL preprint for *J. Power Sources*, 2018](https://www.osti.gov/pages/servlets/purl/1476421)). Internal shorts came from strain localisation tearing the separator ([Zhu et al. 2020, *J. Power Sources* 455:227939](https://doi.org/10.1016/j.jpowsour.2020.227939)). A shell protects the cell by limiting how far it can be pushed in, so stiffness and the gap to the cell are what count.

## Thermal runaway inside a plastic tube

- **What a cell does.** Runaway usually starts with an internal short, makes flammable gas that escapes through the vent or by rupture, and at high charge usually ignites; surface temperatures of about 700 °C are typical (HSE 2023, Executive Summary and §1). Electrical energy is about a third of what a flaming failure releases (same).
- **Energy of this cell.** 0.74 Wh = 2.7 kJ electrical, so roughly 8 kJ in a flaming failure (HSE's one-third ratio applied to FDA's 200 mAh; an estimate).
- **Energy of the shell.** The model is 5167 mm³: 6.5 g of PETG (1.25 g/cm³) or 5.5 g of ASA (1.07 g/cm³), solid. ASA releases 35.3 MJ/kg on combustion ([PolyCore ASA-3012 SDS V1.0](https://polymaker.com/wp-content/tech-docs/PolyCore-ASA-3012_SDS_US_EN_V1.pdf), §10.6), so the ASA shell holds about 195 kJ, about 25 times the cell. No combustion energy for PETG was found in a primary source. **If a cell fire ignites the shell, the shell is most of the fire and nearly all of the smoke.** An aluminium shell holds no fuel.
- **Ignition.** Neither filament is flame-retardant. Bambu PETG Basic: "Flammable and self-extinguishing in the air" (Bambu TDS). Standard ASA filaments are rated UL 94 HB at best (e.g. [Formfutura Premium ASA](https://formfutura.com/datasheets/formfutura-tds-premiumasa.pdf)); ASA auto-ignites at 466 °C (PolyCore ASA SDS), below a venting cell's 700 °C.
- **Fumes.** ASA: CO, HCN, acrylonitrile, styrene and NO (PolyCore ASA SDS §10.5). PETG: CO and CO₂ ([Eastman Spectar 14471 SDS, 2018](https://www.boedeker.com/Portals/0/Safety%20Data%20Sheets%20SDS/Eastman-Spectar-PETG-Copolyester-Boedeker-14471-SDS-Safety-Data-Sheet-2018.pdf)). ASA smoke is the more toxic.
- **Softening first.** Long before burning, the shell softens: Bambu PETG Basic Tg 68 °C, HDT 65 °C at 1.8 MPa; Bambu ASA HDT 100 °C at 0.45 MPa (Bambu ASA TDS V3.0, read through a search snippet). The cell's own limit is 40 °C (JUUL2 manual), so a cell that overheats will warp a PETG shell before it vents.
- **Venting.** The tube is open at both ends, so gas is not trapped and pressure cannot build. The 0.25–0.30 mm side gap is too tight for gas to flow along the cell, so a vent jet will most likely burn straight through the nearest wall.

PETG vs ASA: ASA keeps its shape about 30 °C hotter and resists sun, but burns hotter and makes cyanide-bearing smoke. PETG self-extinguishes and makes simpler smoke, but softens at about 65 °C. For a pocket device that only meets fire if the cell fails, the deciding risk is everyday heat, which favours ASA; neither changes what to do if a cell vents.

## Aluminium tape lining

- **What the tape is.** 3M 425: 0.12 mm thick (0.07 mm foil), non-conductive acrylic adhesive, rated −54 to 149 °C ([3M 425 product page](https://www.3m.com/3M/en_US/p/d/b40067910/)). Other foil tapes, such as 3M 1170, use a conductive adhesive, so a tape's adhesive can't be assumed to insulate.
- **Where it could short.** Inside the shell the foil touches only the internals' plastic case, except at the two ends: the bottom, where the charging contacts and magnet are, and the top, where the pod's contacts meet the device's. A foil edge, a burr, or tape wrapped over the bottom lip could bridge the two charging contacts, or the pod contacts. No source describes how JUUL wires these contacts; a short across the charging pins most likely only loads the dock's 5 V supply, but this is unverified and the battery side could be exposed.
- **Cut and peel.** Foil cut edges are sharp. Sliding the internals in and out over them can scrape the plastic case or peel the tape into a loose conductive flap.
- **Fit.** 0.12 mm per side uses half of the 0.25 mm side play. On the 0.4 mm pod section it also narrows the air inlet that the pod draws through (heat-claims note, claim 4).
- **Benefit is small.** The foil's lateral heat conductance is about 200 × 0.07 mm = 0.014 W/K against about 0.13 W/K for a 0.65 mm aluminium wall, roughly a tenth, and it still sits behind the PETG that insulates it from the air.

Verdict: don't line the shell with foil. If you do, keep it at least 5 mm short of both ends, never wrap the bottom lip, and use a tape with a non-conductive adhesive.

## Charging inside the new shell

- **Heat.** A 200 mAh cell charged in about an hour (NHS HDAS guide: "at least 1 hour") takes about 0.2 A, under 1 W of input; little heat. JUUL specifies charging temperature limits (FDA TPL, values redacted), and the board presumably enforces them. The risk is a cell already warm from chain puffing then charged in a shell that keeps the heat in. A 6.5 W puff draws about 1.8 A from a 200 mAh cell, about 9C: a high rate for a cell that size (estimate from FDA's 6.5 W and 200 mAh).
- **Contact alignment.** The contacts and magnet are part of the internals, so alignment depends on the internals being flush with or proud of the shell's bottom edge. If the shell stands even slightly proud of the contacts, the magnet pulls but the pins touch intermittently, which makes the LED flicker and can arc at the pins (low energy at 5 V). Model `height` is 80.82 mm, against FDA's 80.69 mm for the whole device.
- **Internals sliding.** With no axial retention in the model, the dock's magnet can pull the internals partly out of the shell when the device is lifted off, and inserting a pod can push them out the bottom. Each time the flex joint between cell and board is worked, and if the internals fall out, the cell is dropped bare.
- **Metal debris.** The charging magnet attracts steel debris onto the contacts (a known magnetic-charger problem: [US 9,153,983](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9153983)). This is the same with any shell.

## Documented incidents and recalls

- **No JUUL recall was found.** The Consumer Product Safety Act excludes tobacco products from its definition of a consumer product (15 U.S.C. 2052(a)(5)(B), from memory, not fetched), so FDA's Center for Tobacco Products is the regulator. No FDA safety communication specific to JUUL batteries was found.
- **JUUL's own complaint data (FDA TPL, page 71).** 73 potential battery-related adverse events, some outside the US and some likely not on the authorised products. Of these, 10 needed medical treatment: 9 for burns or blisters to the hand or face and 1 for shock. Two were serious: one hospitalisation for facial burns with loss of two digits, and one with burns to the face, eyes and hands. Whether these were genuine JUUL devices "remains in dispute", because the products were not recovered. FDA recommended post-market surveillance for overheating, fire and explosion.
- **ENDS in general.** FDA counted 143 overheating, fire or explosion incidents for 2009–2015 and 20 more in 2016, and expects underreporting; the US Fire Administration counted 195 incidents (133 injuries, 38 severe) for 2009–2016 from media reports. Both figures come through search snippets of the [USFA report](https://www.usfa.fema.gov/downloads/pdf/publications/electronic_cigarettes.pdf) and FDA material, not read in full. Most involved loose 18650 cells, not sealed pod devices.
- **Standards.** UL 8139 covers the electrical, heating, battery and charging systems of vapes ([UL](https://www.ul.com/services/e-cig-and-vape-battery-and-electrical-certification)). FDA says products that comply with it carry a much lower risk of battery adverse events (FDA brief, read through a search snippet). Whether the JUUL is UL 8139 certified was not found. Any certification or validation covered the stock housing only.

## Hazards, ranked

Likelihood is per device over months of normal use; severity is the worst credible outcome.

| # | Hazard | Likelihood | Severity | Fix | Numbers that matter |
|---|---|---|---|---|---|
| 1 | **Cell damaged in transfer or by loose internals**: the flex between cell and board bent, the cell dented while sliding, internals falling out of the shell | Medium | High: latent damage, failure later during charging | Inspect the cell before fitting: stop if it is swollen, dented or discoloured (JUUL2 manual). Push the internals in by their plastic case, never by the cell. Add axial retention to the model: a detent or bump near the bottom like the pod bumps, or a slotted end ring that leaves the contacts clear. Find out first how the stock housing holds the case. | No retention in `build()`; `clearance` 0.1 gives 0.25 / 0.30 mm play |
| 2 | **Crush or drop damage to the cell**: the shell is about a third as stiff as stock and cracks along layers | Medium (pockets, being sat on, drops) | High | Keep `wall` ≥ 1.6 mm where the cell sits, or go to about 2.3 mm to match stock stiffness if the bulk is acceptable. Print enough perimeters to make the wall solid, with no infill. Retire the device after a hard drop onto its face (JUUL2 manual: impacts can damage battery protections). Run the drop test from the heat-claims note. | `wall` 1.6; `taper_length` 20 and `pod_length` 5 (z 55.8 to 80.8 mm must stay clear of the cell) |
| 3 | **Overheating from ambient heat**: hot car, sun, pocket in summer. The battery's 40 °C limit is passed before the plastic softens; PETG softens at about 65 °C | Medium | Medium to high | Keep the device under 40 °C, as for any JUUL. Print in ASA, and in an opaque colour. | Material; PETG HDT 65 °C |
| 4 | **Heat built up by chain puffing then charging**: PETG keeps the cell's heat in | Low to medium | Medium | Let it cool before docking. Measure the shell at the cell, 30 s after 10 puffs, against a stock shell; if the printed shell's cell area runs more than about 10 °C warmer, stop. | `wall` 1.6 (insulation) |
| 5 | **Short from aluminium tape** at the charging contacts or pod contacts | Medium if taped, zero if not | Medium to high | Don't line it. If you must, see the rules above. | `clearance` 0.1 (tape uses half the play); `pod_wall` 0.4 |
| 6 | **Poor charging contact**: the shell stands proud of the contacts, or the internals shift | Low to medium | Low (flickering, arcing at 5 V) | The internals' bottom face must be flush with or proud of the shell's bottom edge; check with a straightedge. Charge on a hard, non-flammable surface and never unattended overnight. | `height` 80.82 vs FDA 80.69 |
| 7 | **Thermal runaway with a plastic shell**: the shell becomes fuel and, in ASA, gives off HCN | Very low | Very high | Same rules as any lithium device: charge supervised, on a hard surface, away from bedding; stop if it swells, smells or gets hot. A plastic shell does fail without metal fragments, and its open ends vent. | Material; shell mass 5.5–6.5 g |
| 8 | **Loss of grounding or ESD protection** | Very low | Low | None needed; no evidence the shell had this job. | None |

## Corrections to `juul-shell-heat-claims.md`

1. **Wall thickness is out of date.** It says 1.2 mm in the body, tapering over the top 5 mm. The model is now `wall` 1.6 mm, with a 20 mm taper ending in a 5 mm section at 0.4 mm.
2. **Claim 1a is incomplete.** FDA's TPL records typical coil temperatures of 261–289 °C and a maximum of 334 °C. "Designed to stay under 300 °C" holds for typical operation, not the maximum.
3. **Claim 1b's power.** JUUL's own filing lists 6.5 W; Talih et al. measured up to 8.1 W. Both are plausible; they are different measurements.
4. **Claim 3a's limit is too generous for Bambu PETG.** "Treat 75 °C as the limit" comes from Overture's Vicat. Bambu PETG Basic gives Tg 68 °C, HDT 65 °C at 1.8 MPa and 69 °C at 0.45 MPa, matching the 68–70 °C in `prior-art/mk3-agent-network.md`. Use 65 °C as the limit unless the filament is known to be Overture.
5. **Risk 1's framing.** The binding limit in a hot car is the cell's 40 °C (JUUL2 manual), not the plastic's softening point. ASA fixes the shell but not the battery.
6. **Missing source for the device length.** FDA gives 80.69 mm, inside the "80.5 to 87.2" retail spread in `measurements.md`, and 7.00 mm depth.

## Gaps

- The cell's form (pouch or cylinder), its tab location, and where it ends along the device's length. Measure that last one on the internals: it decides whether the 20 mm taper (z 55.8–75.8 mm) overlaps the cell.
- How the stock housing holds the internals' case, axially and in rotation.
- How the charging and pod contacts are wired, and whether shorting them reaches the cell side of the protection circuit.
- The charging temperature limits (redacted in FDA's review), and the original JUUL's own temperature range (only the JUUL2 manual was found).
- No measurement of the JUUL's cell or shell temperature in use or while charging.
