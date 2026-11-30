# JUUL shell: design audit

Scope: `parts/juul-shell/`, `parts/juul-fit-strip/`, `docs/research/juul-shell-heat-claims.md`, against `CLAUDE.md`. Battery/electrical and material/inhalation hazards are covered by separate audits. `previous prints/` holds no JUUL files (battery tubes, Pi mounts, a Post-it holder); `scripts/fix-build123d-mcp.sh` is an MCP setup wizard. Neither bears on this part.

Checked on 2026-11-18: `uv run pytest parts/juul-shell parts/juul-fit-strip` passes (36 tests). `out/juul-shell.stl` matches the current model (17.4 × 9.4 × 80.82 mm, 5167 mm³, about 6.6 g PETG). Wall thicknesses below were measured on the built model by script.

Severity: **Critical** = could make the device unsafe or unusable as built; **High** = likely failure; **Medium** = real but bounded; **Low** = tidy-up.

## Findings, most severe first

### 1. Critical: nothing holds the internals in, and nothing locates them axially

The cavity is one straight prism, open at both ends (`model.py:59`, tested by `test_model.py:54-56`). There is no ledge at the top and no catch at the bottom, and the clearance is 0.1 mm per side over the seal and about 0.25 to 0.3 mm over the rest of the internals (`model.py:34`; `measurements.md:7-10`). So:

- Pushing a pod in pushes the internals down and out of the open bottom.
- JUUL's patent says the pod's electrical contacts are spring-biased and push the cartridge out ([US10709173B2](https://patents.google.com/patent/US10709173B2/en)). In this shell the only thing reacting that spring is the internals' friction, so the pod and internals can part, giving intermittent contact.
- The magnetic dock pulls on the bottom of the internals, not on the shell.
- How far the pod's lower end sits from the bumps depends on where the internals happen to be, so the click is not repeatable (see finding 4).

Prints 1 and 2 both report "internals loose" (`measurements.md:28-29`); print 3 only judged fit, not retention.

*Fix:* add an internal ledge at the top of the body cavity that the seal stops against (sets axial position), and a positive retainer at the bottom: two small snap hooks on the narrow walls, or a separate press-fit bottom cap with an opening for the contacts. Test: shell upright, pod clicked in, shake hard; then pull the pod out 20 times; the internals must not move.

### 2. Critical: the rubber seal no longer seals, opening an air and liquid path through the electronics

The seal atop the internals is 14.0 × 6.0 mm (`measurements.md:9-10`) in a 14.2 × 6.2 mm cavity (`model.py:31-34`, `test_model.py:42-45`): a 0.1 mm gap all round, not a seal. With the bottom open (`test_model.py:54-56`), the device body becomes a second air inlet: a puff draws air from the bottom, past the battery and board, into the pod bay. Likely effects: changed draw and puff-sensor response, and e-liquid or condensate that collects in the pod bay can now run down past the seal onto the board and battery. The seal's evident job, in the stock shell, is to close that path. No source gives the stock shell's inside size, so this rests on the measurements plus the seal's purpose.

*Fix:* make the cavity a separate parameter at the seal band, at or slightly below the seal size (start 13.9 × 5.9 mm, about 0.05 mm squeeze per side), keeping body clearance below it. Test: block the notch and pod-bay gap with tape, seal the pod mouthpiece with a finger, and suck gently on the bottom of the shell: there should be no airflow.

### 3. High: the dock probably can't take the printed shell

JUUL's guide says to "insert the JUUL into the USB charging dock" ([JUUL user guide, NHS London](https://www.transformationpartners.nhs.uk/wp-content/uploads/2020/06/JUUL_e_cig_-User_Guide_HDAS-London.pdf)), and retail listings describe the JUUL1 dock as a cradle the device's end sits in. The stock width is 15.1 mm (`measurements.md:14`). The printed body is 17.4 × 9.4 mm all the way to the bottom (`test_model.py:28-31`), so the end will not enter a cradle sized for the stock body. Then the contacts only reach if the internals stick out, which the magnet will encourage (finding 1). The heat doc's risk 4 (`juul-shell-heat-claims.md:18,34`) covers only the shell ending below the contacts, not the shell being too wide.

*Fix:* measure the dock's socket and the stock body's thickness. Step the bottom of the shell down to stock outer size (or stop the shell a few mm short) so the internals' end cap enters the dock. Make the internals' bottom position a named, tested parameter (flush with the contacts or proud by a measured amount).

### 4. High: the pod-retention model contradicts the print history

`measurements.md:24` says the bumps hold by running 0.2 mm into a 13.6 mm pod per side. But print 1 had a 15.2 mm inside with 0.5 mm bumps (`measurements.md:28`): tips 14.2 mm apart, 0.3 mm clear of a 13.6 mm pod on each side, yet it "held the pod well". Print 2's tips were also 14.2 mm apart and did not click (`measurements.md:29`). So in print 1 something other than the bumps' interference with a 13.6 mm pod held the pod: the pod may be wider where the bump lands, or the stock internals may carry their own detents. JUUL's patent describes "locking gaps on lateral sides" of the pod engaging "locking detents" on the device ([US10709173B2](https://patents.google.com/patent/US10709173B2/en)); the repo doesn't record where those are on this unit.

Consequences: if the bump does not land in a recess, it is a permanent 0.2 mm preload on the wall (finding 6) and the "click" is just friction. If it lands below or above the pod's recess (finding 1 makes that likely), the pod may sit high with poor contact.

*Fix:* first check whether a pod clicks into the bare internals with no shell. Then measure the pod's recesses (position from the pod's bottom, depth, width) and place the bump from the pod's seated position, not from the shell top. Add to `measurements.md` where "bump centre below top 10 mm" (`measurements.md:15`) was measured from. Test retention by force: hang a known weight (e.g. 200 g in a bag) from the pod with the device inverted.

### 5. High: the fit-strip result is confounded and its exported files are stale

- Each fit-strip piece sets its bump tips from its own inside width (`juul-fit-strip/model.py:37`: `bump_tip_gap=width - 2 * p.bump`). Going from 13.8 to 14.2 mm changed the pod interference from 0.4 to 0.2 mm per side as well as the internals fit, so "14.2 × 6.2 best" (`measurements.md:30`) can't separate the two.
- `juul-fit-strip/out/juul-fit-strip.stl` is 16.6 × 36.2 × 30 mm (1.2 mm walls); the current model builds 17.4 × 38.6 × 30 mm (1.6 mm walls). The fit strip that was printed is not the one in `model.py`, and the 1.6 mm wall with the 20 mm taper (`model.py:35,38`) has never been printed. A stiffer wall at the bump raises insertion force.

*Fix:* in the next fit test, hold bump tip gap constant while varying inside size (or vary each alone). Re-export the fit strip or mark its `out/` as from the earlier geometry. Print one full shell before treating 1.6 mm as settled.

### 6. High: the bump wall breaks two project rules and will creep

The bump sits 10 mm below the top (`model.py:41`), which is inside the taper (z 55.8 to 75.8), where the wall is 0.7 mm. The pod section above it is 0.4 mm (`model.py:36`).

- `CLAUDE.md` sets 1.2 mm as the minimum for load-bearing walls; the retention wall is 0.4 to 0.7 mm. `test_model.py:36-39` checks only the body wall.
- `CLAUDE.md`: snap-fit beams must bend within the layer plane. Here the flexing element is the narrow wall above the taper, a vertical cantilever: pushing a bump outward bends it about a horizontal axis, putting tension across the layer lines, the weakest direction (the heat doc quotes 3.5 % elongation across layers, `juul-shell-heat-claims.md:26`).
- If the pod has no recess at the bump (finding 4), the 0.2 mm interference is a constant preload on a thin PETG wall near a warm pod base; PETG's Vicat is 75 °C (`juul-shell-heat-claims.md:14`). Expect stress relaxation: the grip fades over weeks, sooner in a hot car.

*Fix:* carry the bump on a short horizontal finger cut into the narrow wall by a U slot, so it bends within the layer plane, at 1.2 mm thick. Or keep the bump on the body wall at 1.2 mm+ and get the click from a pod recess rather than from wall flex. Add a test that the wall behind the bump is at least 1.2 mm.

### 7. Medium: the V notch leaves 0.4 mm knife-point horns at the top

The notch polygon is wider than the shell at the top (`model.py:62-71`; at z = top its half-width is 7.5 mm, equal to the outer half-width), so the wide faces are cut away completely at the top and the narrow walls end in a 45° bevel (top at z 80.44 mm on the inside face, 80.80 mm outside, measured). What is left is four 0.4 mm thick horns tapering to points (visible in `out/juul-shell.png`). These are the parts gripped when pulling a pod and the parts nearest the lips. They will snag, crack along the layers at the root, and the points are sharp. `test_model.py:33` accepts the low corners without asserting a minimum tip width.

*Fix:* stop the notch short of the edges (leave at least 1.5 mm of wide face at the top corners) and round the notch edges and the horns' tops (0.3 to 0.5 mm radius, or blunt flat tops at least 1 mm wide). Add a test that no top feature is narrower than 1.2 mm.

### 8. Medium: 0.4 mm walls may not slice as designed

A 0.4 mm wall is thinner than Bambu Studio's default wall line width for a 0.4 mm nozzle. Bambu's wiki says walls finer than the line width need a smaller line width, and that paths thinner than the minimum feature size are either dropped or thickened ([Wall generator](https://wiki.bambulab.com/en/software/bambu-studio/wall-generator)). The printed result may be thicker than modelled (squeezing the pod bay) or have gaps. `model.py:36` says "one perimeter".

*Fix:* in Bambu Studio, use Arachne and check the preview of the top 5 mm before printing; or design the pod section at 0.45 to 0.5 mm so it is one full line.

### 9. Medium: elephant's foot at the open bottom

The bottom is printed on the plate (`model.py:6-7`) with no chamfer. First-layer squash narrows the opening exactly where the internals enter, and the fit is 0.1 to 0.3 mm per side.

*Fix:* add a 0.4 mm × 45° inside chamfer at the bottom opening as a named parameter, or turn on elephant-foot compensation.

### 10. Medium: the status LED is covered

JUUL's guide says "the small light on the front of the JUUL will indicate when it needs to be charged" and that the light pulses while charging (user guide above). The shell has no window, so an opaque print hides the charge and fault indication.

*Fix:* measure the LED's position on the internals and add a window, or a 0.4 mm thin spot if printing in a light colour.

### 11. Medium: pod rattle and airflow gap differ from stock

The pod bay is 14.2 × 6.2 mm around a 13.6 × 5.5 mm pod (`measurements.md:11-12`): 0.3 mm per side across the width, 0.35 mm across the thickness, and nothing locates the pod across its thickness (bumps are only on the narrow sides, `model.py:73-82`). JUUL's patent puts the air inlet between the pod and the receptacle (heat doc claim 4), so this gap sets the draw. The heat doc already flags this (`juul-shell-heat-claims.md:25,35`); finding 2's bypass path makes it worse.

*Fix:* make the pod-bay inside a separate parameter from the body cavity, sized from the pod (e.g. 13.8 × 5.7 mm), after finding 2 is fixed so the draw can be compared fairly with stock.

## Inconsistencies between files

| Where | Says | Actually |
|---|---|---|
| `juul-shell-heat-claims.md:3` | Walls 1.2 mm in the body, tapering to 0.4 mm over the top 5 mm, where the pod's lower end sits | `model.py:35-38`: 1.6 mm body, 20 mm taper, then 5 mm at 0.4 mm. The pod goes deeper than 5 mm: the bumps that engage it are 10 mm down. |
| `juul-shell-heat-claims.md:26` | "PETG at 1.2 mm is weaker" | Body is now 1.6 mm |
| `measurements.md:24` vs `:28-29` | Bumps hold by 0.2 mm interference into a 13.6 mm pod | Print 1 held the pod with no interference at that width (finding 4) |
| `measurements.md:30` | 14.2 × 6.2 fit best | Confounded with bump interference; printed with 1.2 mm walls (finding 5) |
| `model.py:4-5` docstring | "The pod section at the top tapers smoothly to thin walls" | The bump, the main load, sits in the taper at 0.7 mm, not in the body |
| `test_model.py:15` | `POD_Z` is "below the notch" | z = top - 2.5 mm is above the notch's flat bottom (top - 5); the test points only miss the notch because they are near the narrow walls |
| `test_model.py:36-39` | Checks `wall >= 1.2` | Says nothing about the load-bearing 0.4 and 0.7 mm sections (finding 6) |
| `juul-fit-strip/out/` | Exports | Older than `juul-fit-strip/model.py` and `juul-shell/model.py`; different size (finding 5) |
| `measurements.md:13` | 80.82 mm "battery length" used as the shell height | Shell height should come from the internals' length plus the pod bay, once the internals are axially located (finding 1) |

## Legal and regulatory (US)

This is a reading of primary sources, not legal advice.

- **A shell is very likely a "component or part", not an "accessory".** The Food, Drug and Cosmetic Act's "tobacco product" includes "any component, part, or accessory" ([21 U.S.C. 321(rr)](https://www.law.cornell.edu/uscode/text/21/321)). FDA defines a component or part as anything "intended or reasonably expected ... to alter or affect the tobacco product's performance". An accessory, by contrast, is not expected to affect performance; FDA's examples are "screwdrivers and lanyards" (21 CFR 1100.3, quoted in FDA's [vape shop guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/interpretation-and-compliance-policy-certain-label-requirement-applicability-certain-federal-food), March 2023, section III). This shell retains the pod, forms one wall of the air inlet, and sets the draw, so it affects performance.
- **Modifying it makes a "new tobacco product".** A new tobacco product includes "any modification (including a change in design, any component, any part ...)" of a product marketed after 15 February 2007 ([21 U.S.C. 387j(a)(1)(B)](https://www.law.cornell.edu/uscode/text/21/387j)). The JUUL device got a marketing granted order on 17 July 2025 ([FDA](https://www.fda.gov/tobacco-products/ctp-newsroom/fda-authorizes-marketing-tobacco-and-menthol-flavored-juul-e-cigarette-products)). FDA's guidance says modifying a product "outside the marketing authorization order ... would generally result in a new tobacco product" needing premarket authorization, plus ingredient listing, constituent reporting and registration (guidance, section IV.1.a). A new tobacco product without an order is adulterated ([21 U.S.C. 387b(6)](https://www.law.cornell.edu/uscode/text/21/387b)).
- **Who is a manufacturer.** Anyone who "manufactures, fabricates, assembles, processes, or labels a tobacco product" ([21 U.S.C. 387(20)](https://www.law.cornell.edu/uscode/text/21/387)). FDA's guidance is written for retail establishments and says "products manufactured at the retail level pose many of the same risks". No FDA source found addresses a consumer modifying their own device for personal use, and none was found of enforcement against one. Making shells for others, sold or given, puts you in the manufacturer definition, and the shell itself (a component) is a tobacco product.
- **Shipping physical shells.** Under the PACT Act, an "electronic nicotine delivery system" includes "any component, liquid, part, or accessory ... without regard to whether [it] is sold separately" ([15 U.S.C. 375(7)](https://www.law.cornell.edu/uscode/text/15/375)). Selling or shipping shells to others therefore brings in PACT Act duties (registration, age verification at delivery, state tax reporting) and the ban on mailing ENDS through USPS (18 U.S.C. 1716E). Age 21 minimum applies (FDA order above).
- **Sharing the STL.** No FDA source found treats a CAD file as a tobacco product, so this is unsettled. The risk rises with how it is presented: posting it as a "JUUL replacement shell" invites the component reading above, makes everyone who prints it a modifier, and uses JUUL Labs' trademark. If shared at all: no "JUUL" in the file name or title, no sale of prints, a plain statement that it modifies an FDA-authorized product and is not tested for safety, and note the open-bottom and seal issues (findings 1 and 2) unless fixed.
- **Warranty.** JUUL's support site lists altered devices, unauthorized accessories, and opening or disassembling the device as excluded from its one-year limited warranty, and says tampering voids it ([JUUL Support: warranty](https://support.juul.com/home/learn/warranty); the page refused direct fetching, read from search snippets). Swapping the shell ends the warranty on that device.
- **State law** (flavor bans, licensing, local device rules) was not checked.

## Suggested order of work

1. Findings 1 and 2 together: a top ledge, a seal band at the seal's size, and a bottom retainer. One new test print of the bottom 15 mm and the top 30 mm.
2. Finding 4: map the pod's recesses and test the pod in bare internals.
3. Findings 3 and 10: measure the dock and the LED.
4. Findings 6 and 7: rework the bump carrier and the notch horns, with tests for minimum wall.
5. Update `measurements.md` and the heat doc to the geometry that is actually printed.

## Sources

- [US10709173B2](https://patents.google.com/patent/US10709173B2/en), JUUL Labs patent: inlet between cartridge and body, locking detents, spring-biased contacts.
- [JUUL user guide (NHS London Healthy Hospitals copy)](https://www.transformationpartners.nhs.uk/wp-content/uploads/2020/06/JUUL_e_cig_-User_Guide_HDAS-London.pdf): dock insertion, status light.
- [Bambu Lab wiki: wall generator](https://wiki.bambulab.com/en/software/bambu-studio/wall-generator).
- [21 U.S.C. 321(rr)](https://www.law.cornell.edu/uscode/text/21/321), [387(20)](https://www.law.cornell.edu/uscode/text/21/387), [387b(6)](https://www.law.cornell.edu/uscode/text/21/387b), [387j(a)](https://www.law.cornell.edu/uscode/text/21/387j), [15 U.S.C. 375(7)](https://www.law.cornell.edu/uscode/text/15/375).
- FDA, [Interpretation of and Compliance Policy for Certain Label Requirement; Applicability of Certain FD&C Act Requirements to Vape Shops](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/interpretation-and-compliance-policy-certain-label-requirement-applicability-certain-federal-food), final guidance, March 2023 ([PDF](https://www.fda.gov/media/102420/download)).
- FDA, [FDA Authorizes Marketing of Tobacco- and Menthol-Flavored JUUL E-Cigarette Products](https://www.fda.gov/tobacco-products/ctp-newsroom/fda-authorizes-marketing-tobacco-and-menthol-flavored-juul-e-cigarette-products), 17 July 2025.
- [JUUL Support: warranty](https://support.juul.com/home/learn/warranty) (via search snippet).
