# JUUL shell: material and inhalation hazards

Part: `parts/juul-shell/`. A printed PETG (or ASA) tube replaces the aluminium shell. The pod clicks into its open top, held by two 0.5 mm bumps; the walls are 1.6 mm in the body and taper over 20 mm to 0.4 mm for the top 5 mm.

Builds on [juul-shell-heat-claims.md](juul-shell-heat-claims.md); its errors are listed at the end.

## 1. Does inhaled air touch the printed plastic?

**Yes, on its way in, before the heater.** JUUL's patent [US10709173B2](https://patents.google.com/patent/US10709173B2/en) describes the inlet as "an air inlet passage formed by the channel and an internal surface of the cartridge receptacle". A channel runs along the pod's outer face, and the receptacle's inner wall closes it. For FIGS. 10A–10C it gives the path: in at the "channel air inlet opening 50", down the inlet passage 51, then through the "tank air inlet hole" 41 into the heater chamber and out of the mouthpiece. The pressure sensor fires the coil once that flow starts.

In our part, the receptacle is the shell's printed inner wall, from the rim down to where the pod seats. Every puff of air is drawn along it.

What that means:

- The air touches the plastic **upstream of the coil**, at room temperature or a little above. It is not hot aerosol passing over hot plastic.
- The gap is set by our numbers. Inside 14.2 × 6.2 mm around a 13.6 × 5.5 mm pod leaves 0.30 mm per side across the width and 0.35 mm across the depth. Any loose plastic in that gap (stringing, a flake off a bump, a seam blob) sits directly upstream of the tank inlet hole and the coil.
- I found no teardown that photographs the inlet on the commercial pod. The patent shows it but does not prove the product matches. *Check:* look for a groove on the pod's sides, and see whether the draw changes when you cover the rim gap with a fingertip.

No source measured emissions from plastic in a vape's inlet stream. Everything below on VOCs is inferred from printing-emission studies.

## 2. Off-gassing and residues

| Material | What is in it | What comes off | Source |
|---|---|---|---|
| Bambu PETG Translucent (the clear "glass-look" filament is probably this or PETG HF) | "PETG 99 %, CAS 25640-14-6", plus an unnamed component "<1 %" | Not stated | [Bambu PETG Translucent SDS (EMTEK, 2023-12-28)](https://cdn.shopify.com/s/files/1/0720/9510/5316/files/JPMSDS_MSDS_Bambu_PETG_Translucent.pdf), Japanese; section 3 read with pdftotext. I found no SDS for PETG Basic. |
| PETG (Print-Me brand), printed at 240 °C | — | Lowest emission rate and fewest compounds of the four filaments tested. Mainly acetaldehyde, possibly formic acid. More than ten times lower than ABS. | [Wojnowski et al. 2022, *Molecules* 27:3814](https://pmc.ncbi.nlm.nih.gov/articles/PMC9229569/) |
| ASA (Print-Me brand), printed at 240 °C | Copolymer CAS 26299-47-8 or 25852-38-4. SDSs name styrene, acrylonitrile and butyl acrylate as residual monomers but give no ppm. | Styrene dominates, under a quarter of ABS's rate. Also acetophenone and α-methylstyrene. Acrylonitrile was not reported. | Wojnowski 2022; [eSUN ASA SDS](https://www.esun3d.com/uploads/ASA-MSDS.pdf); [Raise3D ASA SDS](https://s1.raise3d.com/2026/04/Raise3D-Premium-ASA_SDS_EU_EN_V5.3.pdf) |

- Wojnowski's thermogravimetry showed "little mass change from 40 to 240 °C" for printed parts. At the temperatures our wall can reach (below 75 °C, or the part has failed anyway), the bulk polymer is not breaking down.
- The worry is residual monomer. Acrylonitrile is IARC Group 1 ([IARC Monographs vol. 136, 2024](https://publications.iarc.who.int/646)), and styrene is Group 2A (IARC vol. 121, 2018; not re-checked here). PETG has neither monomer.
- Ultrafine particles and oligomers come off during extrusion, so they are a hazard to whoever is in the room while printing. Wojnowski notes that particulates may matter more than VOCs there. They are not a property of the finished part.
- Colourants: the SDS's "<1 %" is the only data. Clear or natural filament carries the least pigment.

**Verdict:** PETG put into the inlet stream adds a very small, unquantified VOC load at ambient temperature. ASA adds styrene and possibly trace acrylonitrile, so it is the worse choice for the air path, even though it is better on heat.

## 3. Lips and skin

- **Food-contact status covers the resin, not the print.** The PETG copolymer resin is listed under [21 CFR 177.1315](https://www.law.cornell.edu/cfr/text/21/177.1315), with an extractables limit of 0.23 µg/cm². Bambu's PETG Basic product text says the certification covers the filament material and not the printed part, which depends on nozzle hygiene and the printing environment. That wording comes from [retailer copies](https://www.memoryexpress.com/Products/MX00137780); I didn't find the official wiki page. I found no food-contact listing for ASA filament.
- **Layer lines trap residue.** Printed surfaces hold bacteria in the gaps between layers, and smoothing, coating and heat treatment reduce this ([Analecta Technica Szegedinensia](https://ojs.bibl.u-szeged.hu/index.php/analecta/article/download/44893/43564/56501), read only through search snippets). In dishwasher-versus-hand-wash tests, the dishwasher cut bacterial load more ([Kailo et al.](https://real.mtak.hu/247468/1/446-article-p135.pdf), snippet). On a nicotine device, the residue is nicotine and saliva, not food.
- **Cleaning:**
  - Don't use a dishwasher: hot cycles approach PETG's 75 °C Vicat.
  - Don't use acetone on ASA, which it dissolves.
  - Warm soapy water and isopropyl-alcohol wipes are fine for both; this is general practice, with no source specific to these filaments.

## 4. E-liquid on the plastic

- **Skin exposure.** NIOSH gives nicotine the skin notation SK: SYSDIR (IRR)-SEN, because it is "readily absorbed through the skin and is systemically available" ([NIOSH 2015-234](https://www.cdc.gov/niosh/publications/numbered/2015-234.html)). Under GHS, its dermal classification is Acute Tox. 1. A pod holds about 40 mg of nicotine (JUUL's figure; 39–48 mg measured), as 5 % by weight in 0.7 mL ([PMC8460696](https://pmc.ncbi.nlm.nih.gov/articles/PMC8460696/); [Jackler & Ramamurthi 2019](https://stanfordhealthcare.org/publications/496/496703.html)).
  - A leak wicks into the layer gaps and the gap at the pod, and stays there.
  - Brief skin contact from a damp shell gives an adult a small dose. A child or pet mouthing a soaked shell is the real concern.
- **Attack and permeation.** I found no primary data for PETG or ASA against propylene glycol, glycerol, nicotine or benzoic acid. Eastman's chemical-resistance bulletins for Eastar copolyesters exist ([TRS-145](https://www.eastman.com/Literature_Center/T/TRS145.pdf)), but they blocked download.
  - Glycols and weak acids are generally mild on both polymers (my inference, not sourced).
  - The likelier failure is environmental stress cracking where the plastic is under strain: at the bumps and the 0.4 mm lip that flex on every click. Styrenics such as ASA are generally more prone to this than PETG (also unsourced).
- *Test:* soak an offcut of each candidate filament, and one flexed fit strip, in e-liquid from a burst pod for 7 days. Then wipe, weigh, and look for crazing or whitening at the bumps.

## 5. Pod falling out, and children

- The stock receptacle uses detents on its lateral sides that engage locking gaps on the pod (US10709173B2, FIG. 28D). Our bumps copy that, but they are printed, small, and the first thing to creep with heat or crack with e-liquid.
- A loose pod is a small part. Its inserted section is 13.6 × 5.5 mm, so it passes the 31.7 mm small-parts cylinder (16 CFR 1501, from memory, not re-checked). It also holds about 40 mg of nicotine.
- Federal child-resistant packaging law exempts "sealed, pre-filled, and disposable" cartridges ([15 U.S.C. 1472a](https://www.govinfo.gov/content/pkg/PLAW-114publ116/html/PLAW-114publ116.htm); [CPSC FAQ](https://www.cpsc.gov/FAQ/Liquid-Nicotine-Packaging)). Nothing on the pod itself keeps a child out. Nearly 90 % of e-liquid exposures reported to poison centres are in under-5s, and ingesting e-liquid is worse than inhaling it ([KFF Health News, citing poison-centre data](https://kffhealthnews.org/health-industry/child-nicotine-poisonings-surge-electronic-cigarettes-vapes/); secondary source).
- A cracked shell also leaves the bare lithium-ion cell and board exposed (see heat-claims risk 2).

## Hazards ranked

| # | Hazard | Likelihood | Severity | Fix |
|---|---|---|---|---|
| 1 | **Debris in the inlet.** Stringing, a flake off a bump, or a seam blob in the 0.3 mm gap is drawn toward the tank inlet hole and can reach the coil, where it is heated well above PETG's processing range. | Medium: the bumps and the 0.4 mm lip are fine features. | Medium: burnt plastic is inhaled directly. | Before first use, inspect the inside of the top 15 mm with a light, scrape off any strings, and blow it out. Avoid seams and supports inside the rim. A small chamfer on the inner rim edge stops it shaving the pod on insertion. Do not sand inside the rim, because the dust ends up in the inlet. |
| 2 | **Nicotine soaks into the shell** after a leak, giving skin exposure and a mouthing risk for children or pets. | Medium: pods do leak. | Low for an adult; high for a child. | Wipe at once. Replace the shell if liquid has wicked into it, because a printed part can't be cleaned out. Store it out of reach. Print with more perimeters or a higher flow on the outer wall to close the gaps. |
| 3 | **Pod pops out** because the bumps creep (heat) or crack (e-liquid stress cracking). | Low to medium | High if a child gets the pod | Use PETG (better crack resistance), keep bumps at 0.5 mm, and check the click weekly. Retire the shell at the first whitening around a bump. Don't add retention by narrowing the gap, because that chokes the inlet (#5). |
| 4 | **VOCs from the wall** into the inlet stream | Low with PETG; low to medium with ASA | Low with PETG; medium with ASA (styrene, possibly trace acrylonitrile) | Use PETG, natural or clear with the least colourant, for any part in the air path. If heat forces ASA, leave the print to air out for a week or more before use (common practice, unsourced) and keep it below the dashboard temperatures in the heat note. |
| 5 | **Inlet gap off stock**, changing the draw or firing | Medium | Low, because the coil is temperature-limited | Covered as heat-claims risk 5. If the draw is off, change `clearance`, not the bumps. |
| 6 | **Hygiene at the lips** | Medium | Low | Wash with warm soap and water, and wipe with isopropyl alcohol. No dishwasher, and no acetone on ASA. Keep the shell's top below the mouthpiece so the lips touch the pod, not the print. |
| 7 | **Printing emissions** (UFP, VOCs) affect the person, not the part | Each print | Low to medium | Keep the X1C's enclosure closed and let it finish, then vent the room before opening it. |

**The material conflict:** ASA wins on heat (Vicat 106 °C against PETG's 75 °C) and loses on emissions and stress cracking. For this part, choose PETG and keep it off the dashboard. Switch to ASA only if heat test 1 in the heat note fails.

## Numbers in `model.py` that matter

- `clearance` (0.1) together with `inner_width`/`inner_depth`: the 0.30 and 0.35 mm inlet gap that air flows through over the plastic.
- `bump_tip_gap` (13.2), `bump_diameter` (2.0), `bump_from_top` (10): retention (hazard 3), and the features most likely to shed debris or crack.
- `pod_wall` (0.4) and `pod_length` (5): the thinnest, hottest and most flexed plastic, in the air path.
- `notch_depth` (5) and `notch_flat` (5): how much of the rim sits near the lips, and where leaked liquid collects.
- Material, which is not a `Params` field: PETG over ASA, clear or natural.

## Errors and stale points in juul-shell-heat-claims.md

- It says walls are 1.2 mm and taper "over the top 5 mm". `model.py` now has `wall=1.6`, a 20 mm taper, then 5 mm at 0.4 mm.
- Claim 1b says power is held to an "average of 215 °C per puff". [Talih 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC7341718/) calls 215 °C a peak in its abstract and an average in its bullet points. It gives the coil as 1.6 Ω, but 1.66 Ω in Table 1. The 8.1 W figure is confirmed.
- Claim 4's inlet description is confirmed and sharpened above. The inlet runs the length of the pod's insertion along our wall, not only at the notch.
- Unchecked: the "3.5 % elongation across layers" figure from the Overture TDS.
