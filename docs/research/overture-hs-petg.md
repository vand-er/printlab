# OVERTURE High Speed PETG, Transparent: material data for the JUUL shell

Filament: OVERTURE High Speed PETG, 1.75 mm, Transparent. Part: `parts/juul-shell/`. The earlier notes ([heat claims](juul-shell-heat-claims.md), [material safety](juul-shell-material-safety.md), [battery safety](juul-shell-battery-safety.md)) assumed Bambu PETG Basic or "Overture PETG" without a version.

How each figure was read: **[read]** means I read the primary document myself; **[snippet]** means I saw it only in a search-result summary.

## 1. Which datasheet is this filament?

Overture publishes one PETG TDS and one PETG SDS, with no separate "High Speed" documents. Its [download page](https://overture3d.com/pages/download) [read] links the PETG TDS V5.2 and SDS V2 next to six "High Speed PETG" product pages.

The PETG formula changed in late 2025:

| | Old formula: TDS V5.1, Aug 2024 | New formula: TDS V5.2, Dec 2025 |
|---|---|---|
| Source | [V5.1 PDF](https://overture3d.com/cdn/shop/files/OVERTURE_PETG_TDS_EN_V5.1_123e751e-a4eb-400d-b809-f102c6e7e0d8.pdf) [read] | [V5.2 PDF](https://overture3d.com/cdn/shop/files/OVERTURE_PETG_TDS_EN_V5.2.pdf) and the [download-page copy](https://overture3d.com/cdn/shop/files/OVERTURE_PETG_TDS_EN_V5.2_2.pdf) [read] |
| Nozzle | 230–250 °C | 230–260 °C |
| Bed | 80–90 °C | 65–70 °C |
| Speed | 30–50 mm/s | < 300 mm/s |

Overture's [blog post of 13 Jan 2026](https://overture3d.com/blogs/overture-blogs/introducing-overture3d-new-petg-filament) [read] announces the new formula with exactly these packaging changes ("up to 300 mm/s", 230–260 °C, bed 65–70 °C). It also says old and new packaging "may ship at random".

**So "High Speed PETG" is the V5.2 formula, but a spool may be either.** The official product page still shows Vicat 85.1 °C and 230–250 °C [snippet, from a search summary of overture3d.com/products/overture-high-speed-petg; the page itself returned HTTP 429 every time]. Those are V5.1 numbers. *Check the spool label:* 230–260 °C, bed 65–70 °C and 300 mm/s mean V5.2; 230–250 °C, bed 80–90 °C and 30–50 mm/s mean the old formula.

## 2. Heat

| Property | Overture HS PETG (V5.2) | Overture PETG, old formula (V5.1) | Bambu PETG Basic (TDS V2.0) | Kingroon PETG HS (TDS V1.0, Dec 2025), a comparable high-speed PETG |
|---|---|---|---|---|
| Vicat (ISO 306) | **75 °C** | 85.1 °C | 78 °C | 70 °C |
| HDT 1.8 MPa (ISO 75) | Not given | Not given | 65 °C | 62 °C |
| HDT 0.45 MPa | Not given | Not given | 69 °C | 69 °C |
| Tg (DSC) | Not given | Not given | 68 °C | 66 °C |
| Melting point | "N/A" | "N/A" | 225 °C | 214 °C |
| Source | V5.2 TDS [read] | V5.1 TDS [read] | [Bambu TDS V2.0, Additive-X copy](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/580/product_id/2330) [read] | [Kingroon TDS](https://wiki.kingroon.com/kingroon_petg_hs_technical_data_sheet_v1.0.pdf) [read] |

- **Overture publishes no Tg or HDT for any PETG version.** That data doesn't exist publicly.
- **Inferred HDT, not measured:** In both sheets that give Vicat and HDT, HDT at 1.8 MPa sits 8–13 °C below Vicat (Bambu 78 → 65, Kingroon 70 → 62). Applied to Overture's 75 °C, that puts its HDT at roughly 62–67 °C.
- **Lower than both old Overture PETG and Bambu Basic.** The reformulation cost about 10 °C of Vicat. Kingroon HS and Bambu PETG HF also lose a few degrees against their standard PETGs; Bambu's HF figures (Tg 66 °C, Vicat 70 °C) are [snippet] only. Lower heat resistance looks typical of high-speed PETG.
- **Overture's SDS** gives "Melting point/Freezing point 220 °C" [read], which conflicts with the TDS's "N/A". The SDS is dated July 2024, before the new formula.
- An older [V1.1 TDS, Jan 2024](https://cdn.shopify.com/s/files/1/0207/3624/5824/files/OVERTURE_PETG_TDS_EN.pdf) [read] gave Vicat 84 °C. Only V5.2 applies here.

## 3. Mechanical properties that matter for the shell

| Property | Overture HS (V5.2) | Bambu PETG Basic |
|---|---|---|
| Young's modulus X-Y / Z | 2311 ± 92 / 2200 ± 52 MPa | 1460 ± 190 / 1120 ± 130 MPa |
| Tensile strength X-Y / Z | 47.9 ± 4.8 / 45.7 ± 1.7 MPa | 48 ± 5 / 39 ± 3 MPa |
| Elongation at break X-Y / Z | 9.3 ± 6.5 / **3.5 ± 2.2 %** | 11.2 ± 0.8 / 5.7 ± 0.6 % |
| Notched Charpy, X-Y | **4.85 ± 0.35 kJ/m²** | 21.6 ± 1.8 kJ/m² |
| Unnotched Charpy, X-Y / Z | 20.2 ± 3.4 / 15.7 ± 3.9 kJ/m² | 52.7 ± 2.4 / 13.6 ± 0.8 kJ/m² |
| Density | 1.3 g/cm³ | 1.25 g/cm³ |
| Specimen print | 240 °C, 45 mm/s, bed 80 °C, 100 % infill, 24 h at room temperature | 255 °C, 150 mm/s, 100 % infill, annealed and dried at 65 °C for 8 h |

Both columns are [read] from the TDSs.

- **Stiffer but more notch-sensitive.** It is about 1.6 times as stiff as Bambu Basic, with about a quarter of the notched impact strength and less elongation across layers. Bambu annealed its specimens and Overture didn't, so the gap may be smaller than it looks, but the direction holds.
- **What this means for the part (my inference):**
  - The pod bumps, the 0.4 mm lip and the layer lines are the notches.
  - Cracks at the bumps on clicking, and splits along layers in a drop, are more likely than with Bambu Basic.
  - Crush stiffness is better.
- **Melt index fell** from 11.2 to 8.8 g/10 min at 240 °C, so the "high speed" formula is not simply a lower-viscosity resin.

## 4. Resin, additives, colourant, compliance

- **Resin and additives: not disclosed.** The blog speaks only of a formula with "6x faster" printing and higher stiffness and impact strength [read]. Neither the TDS nor the SDS names a resin grade, a supplier, flow modifiers or plasticisers.
- **SDS V2.0, 29 Jul 2024** ([PDF](https://overture3d.com/cdn/shop/files/PETG_SDS_US_EN_V2_16757a4d-532d-467b-83fc-490548b88337.pdf)) [read]:
  - Composition: "This product does not contain hazardous ingredients above cut-off value according to HCS2012." No CAS number and no percentages.
  - Colour "Transparent"; odourless; not GHS-classified.
  - Written by Hangzhou C&K Testing. It predates the new formula.
- **Colourant in the clear version:** no data. The SDS describes a transparent product with no colourant listed. Bambu's translucent SDS, cited in the material-safety note, at least gives "<1 %"; Overture gives nothing.
- **REACH:** [AiT report AiTSZ-250819004R02, 3 Sep 2025](https://cdn.shopify.com/s/files/1/0207/3624/5824/files/REACH-All_Product.pdf) [read]:
  - All 250 SVHCs are below 0.1 % ("N.D.").
  - The sample was "Overture 3D Printing Filament", a mix of several samples ("The result(s) shown on this report may be different from the content of any homogeneous material").
  - No material is named, and the samples were received before the Dec 2025 formula.
- **RoHS:** [certificate AiTSZ-250819004R01RC09, 3 Sep 2025](https://cdn.shopify.com/s/files/1/0207/3624/5824/files/ROHS_All_Product_certificate.pdf) [read]. It covers the same generic sample and is "based on a single evaluation of one sample".
- **Food contact:** none. Overture's pages, TDS and SDS make no FDA, EU 10/2011 or food-safe claim. No search turned one up [snippet]. The resin-level 21 CFR 177.1315 listing from the material-safety note can't be assumed, because the resin isn't named.

## 5. Emissions (VOC, UFP)

- **No emission data exists for this filament** or for any high-speed or high-flow PETG. Searches found none, and Overture's SDS gives VOC as "Not available" [read].
- **Closest data, standard PETG:**
  - [Bernatikova et al. 2021, *IJERPH* 18:929](https://pmc.ncbi.nlm.nih.gov/articles/PMC7908560/) [read; summarised through the fetch tool]. Filament PM PETG on a Prusa MK2 in a sealed 0.29 m³ box.
  - Particles: 3.88 × 10¹⁰ in total, about 1.3 × 10⁹ per gram printed.
  - VOCs: about 550 ppb total, mainly xylene, toluene and ethylbenzene. Benzene appeared at 250 °C and above, and styrene was found in 4 of 6 runs; the authors note it may come from printer parts.
  - Total VOC rose with nozzle temperature.
  - Wojnowski 2022, already in the material-safety note, found PETG the lowest emitter of four filaments at 240 °C.
- **Inference:** printing at the low end of 230–260 °C should keep VOCs at the low end. A slow print runs for longer, so the room gets a larger total dose (see §7).

## 6. Flammability and combustion

- **Overture SDS** [read]:
  - Flammable properties "Not available"; auto-ignition "Not available".
  - Hazardous combustion and decomposition products: "Carbon oxides".
  - NFPA and HMIS flammability rating: 1.
- **No UL 94 rating** for any Overture PETG. Eastman Eastar 6763 PETG resin is UL 94 HB at 1.14 mm with an oxygen index of 24 % [snippet, Eastman datasheet via search]. Expect HB: it burns slowly and is not flame-retardant.
- **Heat of combustion:** no figure for PETG in any source found, as before.
- **Shell mass at 1.3 g/cm³:** 5167 mm³ makes 6.7 g, up from 6.5 g.

## 7. Print settings, and printing slow (20 mm/s, 0.1 mm layers)

- **Overture's settings** (V5.2) [read]:
  - Nozzle 230–260 °C, bed 65–70 °C, fan on, under 300 mm/s.
  - Dry at 60 °C for 5 h. Retraction 0.8–3 mm.
  - Its strength figures were measured on parts printed at 240 °C and 45 mm/s.
- **Clarity**: [Wang et al. 2024, *BioResources* 19(1):500](https://bioresources.cnr.ncsu.edu/wp-content/uploads/2023/11/BioRes_19_1_500_Wang_J_Effect_Slicing_Param_Light_FDM_3D_Printed_PETG_23056.pdf) [read, pp. 1–6]
  - Setup: transparent PETG (Miracle 3D), walls 1 mm thick and 50 mm tall, 230 °C, 100 % infill. That is close to our shell wall.
  - **0.1 mm layers were the least clear.** Visible transmittance was about 74–81 % at 0.1 mm, about 87–90 % at 0.2 mm, and in between at 0.3 mm (read off Fig. 3). The authors put it down to thicker, over-packed walls absorbing more light.
  - **20 mm/s was less clear than 40 mm/s.** Longer time in the hotend boils off more moisture into bubbles.
  - Best results came from 0.2 mm layers, 110 % flow and 40 mm/s.
  - Only one filament and printer were tested, so treat it as a direction, not a number.
- **Clarity, vendor guides:** most favour slow speeds (15–30 mm/s) and higher temperatures (250–270 °C), with little fan [snippet; Flashforge, Bambu forum, Facfox]. This conflicts with Wang; neither tested the Overture HS.
- **Strength:** [Valvez et al. 2022, *Polymers* 14:2564](https://pmc.ncbi.nlm.nih.gov/articles/PMC9269443) [read through the fetch tool]
  - Neat PETG, 0.6 mm nozzle, 0.2–0.4 mm layers.
  - Print speed was not significant for bending strength (p = 0.188).
  - Nozzle temperature was significant (p = 0.007), with 265 °C best.
  - 0.1 mm layers were not tested. No study found tests 20 mm/s at 0.1 mm on this filament.
- **What this means for the part (my inference):**
  - Hotter helps layer bonding more than slower does.
  - On a small tube, 20 mm/s with the fan on makes long layer times, so each layer lands on cooler plastic. That can weaken bonding across layers, which is the 3.5 % direction.
  - Print at 245–255 °C and keep the fan low on the walls.
  - Dry the spool first: slow printing magnifies moisture bubbles.
  - For clarity, 0.15–0.2 mm layers are likely better than 0.1 mm.
- **Inner surface:** for the inlet gap, the smoothness and stringing of the inner wall still matter more than clarity (material-safety hazard 1).

## 8. What changes in the three earlier reports

**juul-shell-heat-claims.md**
- **Claim 3a:**
  - Its source (Overture TDS V5.2, Vicat 75 °C) is in fact the High Speed formula, so "treat 75 °C as the limit" quotes the right sheet.
  - But 75 °C is a Vicat value. The likely HDT at 1.8 MPa is about 62–67 °C (inferred, §2).
  - The Polymaker Tg 81 °C and HDT 78 °C it cites alongside belong to a different product. Drop them as support.
- **Risk 1:** the 75 °C oven test is above the probable HDT. Expect creep at 75 °C. Run the test at 60–65 °C if the aim is to find a safe margin.
- **Risk 3:** "above 75 °C, stop" should read "above about 60 °C, stop".
- **Elongation:** "3.5 % elongation across layers in Overture's TDS" is confirmed: 3.5 ± 2.2 % (Z), V5.2. The material-safety note listed this as unchecked.
- **Claim 3c:** the ASA margin over this PETG is 106.2 − 75 ≈ 31 °C on Vicat. Unchanged.

**juul-shell-battery-safety.md**
- **Correction 4** says to use 65 °C as the limit "unless the filament is known to be Overture", which implies Overture is better. **That no longer holds.** Overture HS has a lower Vicat than Bambu Basic (75 against 78 °C) and publishes no HDT. Keep 65 °C as the limit, or about 62 °C to be cautious.
- **Crush stiffness**, recalculated with Overture's E = 2.31 GPa (X-Y):
  - 2.31 × 1.6³ ≈ 9.5 against aluminium's 19, so the body is about **half** as stiff as stock, not a third.
  - Matching stock needs about **2.0 mm**, not 2.3 mm.
  - The 0.4 mm top is about 1/130 as stiff, not 1/200.
- **Breakage:** "PETG breaks at 5.7 % elongation across layers" is **3.5 % (± 2.2)** for this filament. Notched impact is 4.85 kJ/m², against 21.6 for Bambu Basic.
  - Drop and crush cracking (hazard 2) is more likely than the note assumed, even though stiffness is better.
- **Shell mass:** 6.7 g at 1.3 g/cm³, not 6.5 g.
- **Softening first:** "Bambu PETG Basic Tg 68 °C, HDT 65 °C" becomes "Overture HS PETG: Vicat 75 °C; Tg and HDT not published, HDT likely 62–67 °C".
- **Fumes:** "PETG: CO and CO₂ (Eastman Spectar SDS)" is matched by Overture's own SDS, "Carbon oxides". The self-extinguishing claim was Bambu's; Overture makes no such claim.
- **Hazard 3:** "PETG HDT 65 °C" is unchanged in value, but now as an estimate.

**juul-shell-material-safety.md**
- **§2 table:**
  - The Bambu Translucent SDS row doesn't apply. For this filament, the SDS lists no ingredients above cut-off, no CAS number and no colourant figure.
  - The REACH and RoHS reports cover an unnamed mixed sample from before the reformulation.
- **§3:** the 21 CFR 177.1315 resin listing can't be assumed, because Overture doesn't name the resin. There is no food-contact claim of any kind, as against Bambu's resin-level wording.
- **Dishwasher:** "hot cycles approach PETG's 75 °C Vicat" still holds, and is stronger given an HDT probably in the 60s.
- **Conflict paragraph:** "Vicat 106 °C against PETG's 75 °C" is correct for this filament.
- **Hazard 3:** "Use PETG (better crack resistance)" is weaker for this filament: notched impact is 4.85 kJ/m², and elongation across layers is 3.5 %.
  - Retire at first whitening around a bump, as before.
  - The fit-strip flex test is now more important.
- **Unchecked figure:** the 3.5 % is now checked (see above).

## Gaps

- Tg, HDT, UL 94 and heat of combustion for Overture HS PETG: not published.
- Resin grade, supplier, additives and colourant: not disclosed.
- An SDS, REACH or RoHS document that names the new formula: none exists. All predate Dec 2025.
- Emissions from any high-speed PETG: no study found.
- The official product page could not be read directly (HTTP 429). Its stale Vicat of 85.1 °C is from a search snippet.
