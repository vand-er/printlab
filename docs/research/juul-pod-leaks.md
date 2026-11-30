# JUUL pod leaks, and what the shell can do about them

Part: `parts/juul-shell/`. Builds on [juul-shell-material-safety.md](juul-shell-material-safety.md) (inlet path, nicotine on plastic) and [juul-shell-design-audit.md](juul-shell-design-audit.md) (findings 1, 2 and 11). The pod bay stays 14.2 × 6.2 mm around a 13.6 × 5.5 mm pod (about 0.3 mm per side), because the user wants the pod's fit unchanged.

**Source tags.** **[D]** read directly: patent text downloaded and searched, FDA PDF converted to text and read. **[S]** search snippet only: JUUL's support site returned 401 to direct fetches, so every JUUL support quote is from a snippet. **[I]** my inference, unsourced.

## 1. How liquid gets out of a JUUL pod

### The pod's layout (US10709173B2, the original JUUL patent) [D]

- Inlet: air enters at the "channel air inlet opening 50", runs down the "air inlet passage 51" formed by a channel on the pod's outer face and the receptacle's inner wall, enters the heater chamber through the "tank air inlet hole 41", and passes over the wick and coil.
- The heater sits at the contact end of the pod. The aerosol leaves up a cannula through the tank to the mouthpiece.
- The opening is set by the receptacle's notch: "The size of the channel air inlet 50 may be varied by altering the configuration of the notch in the cartridge receptacle 21". So the shell's V notch is part of the inlet.
- The wick's capillary pathway is "small enough to prevent leakage ... during normal operation, including when applying pressure (e.g., squeezing) the cartridge". One embodiment (FIG. 30) has "absorbent pads 3019" between the tank and the mouthpiece.
- Pogo-pin or spring contacts "tend to push the cartridge out", and side detents hold it in. The click means the pod "is properly seated".
- JUUL's support advice to tap the pod mouthpiece-up "to help air bubbles rise and re-saturate the wicks" [S] confirms that the wick sits at the bottom, under the liquid.

### Why liquid leaves the reservoir (US12256784B2, a later JUUL cartridge patent) [D]

The patent explains that air in the reservoir's void space ends up at a higher pressure than ambient, which "may lead to liquid vaporizable material leaking out of the reservoir, for example through the wick". It names four causes:

1. **Heating the headspace air**, "by holding the reservoir in a hand, taking the vaporizer from a cold area to a warmer area".
2. **Squeezing**: "mechanical forces that may distort the shape of and thereby reduce the interior volume of the reservoir".
3. **A rapid drop in ambient pressure**: an airplane cabin, a car or train in a tunnel, or a window opened at speed.
4. **The puff itself.** Puffing leaves a vacuum in the reservoir, which needs a vent. A vent can itself leak.

The fuller the headspace (a partly used pod), the worse it gets. This patent's overflow collector and microfluidic vent may belong to JUUL2 or later pods. Nothing I found says the original JUULpod has them.

### Leak modes, and where the liquid ends up

| Mode | Source | Where it goes |
|---|---|---|
| Hard draws pull liquid "up into the air path" | JUUL support [S]: "Avoid aggressively puffing or using extreme suction as this can force liquid up into the air path." Also don't squeeze the mouthpiece with teeth or lips [S]. | The mouthpiece and mouth. FDA counted 4 of 12 public adverse-event reports as "related to leaky pods or contamination", with "oral mucosal exposure" ([FDA TPL review, July 2025](https://www.accessdata.fda.gov/static/searchtobacco/7-10-25/Juul-TPL-Rev-Multiple-STNs.pdf), p. 70) [D]. |
| Headspace expansion from warmth, altitude or squeezing pushes liquid out through the wick | US12256784B2 [D]. JUUL support: humidity or "drastic altitude change" may cause "a minor amount of condensation or leakage"; "dispose of partially used JUULpods before you get on a plane" [S]. | Out of the wick into the heater chamber. From there, out of tank inlet hole 41 into the inlet channel, which our shell's wall closes, and down to the pod-bay floor at the contacts [I, from the patent's layout]. |
| Residue on the contacts | JUUL support: "Residue or moisture on the contacts ... can cause a connection issue ... related to the internal sensor"; this is under "My JUUL lights up ... when I am not using it" [S]. | The pod and device contacts at the bay floor. |
| Liquid reaching the electronics | US12256784B2 [D]: the body has a "resilient seal 115", which "may be a gasket", to "separate an airflow path from other parts of the vaporizer" and to surround the pressure sensor. It guards against "vaporizable material that leaks from a reservoir and/or condenses". Unwanted liquid "may cause ... altered pressure readings ... degradation of the pressure sensor". Also: "Leaks in the seal 115 may also result in a user inhaling air that has passed over parts of the vaporizer". | Past the seal, onto the sensor, board and battery. |
| Pod not seated | JUUL patent: the click marks proper seating [D]. JUUL2 support: "Fully remove and reattach your JUUL2 pod. You should hear a click" [S]. | No source links a part-seated pod to leaks. It does cause bad contact, and that tempts harder draws [I]. |
| Damaged pod seals | No primary source found. JUUL support: for "an excessively leaky JUULpod", save it and contact the Care Team [S]. | — |

I found no peer-reviewed study that measures JUUL leakage. Industry test methods (search snippets) lay consumables upside down and then horizontal on absorbent paper for at least 6 hours each (AFNOR XP D90-300-1; Chinese GB standard), or combine 22 and 42 °C, shaking, and pressure down to 800 mbar (a Philip Morris abstract at [CORESTA](https://www.coresta.org/abstracts/determination-leakage-e-vaping-products-30253.html)) [S]. Those are the stresses the industry treats as causing leaks.

## 2. What the shell controls

| Factor | Does the shell affect it? | Why |
|---|---|---|
| **Seal between pod bay and electronics** | **Yes, strongly.** | The "rubber top" ([iFixit teardown](https://www.ifixit.com/Teardown/Juul+Teardown/115957) [D]) is very likely JUUL's seal 115 [I]. A seal seals only when squeezed, and that squeeze comes from the shell's wall. Ours leaves 0.1 mm of clearance around it (audit finding 2). With the bottom open, a puff can also draw air, and any liquid pooled on the seal, down past the board. |
| **Seating depth and squareness** | Yes. | Depth is set where the bumps meet the pod's locking gaps, against the push of the spring contacts. The internals have no axial stop (audit finding 1), so the seal and contacts can sit at varying heights and change contact preload. The pod can tilt in a 0.3 mm gap, because nothing locates it across its thickness. |
| **Inlet channel** | Yes. | The shell's wall is one side of passage 51, and the notch sets inlet opening 50 [D]. A tighter inlet means more vacuum at the wick for the same draw, which pulls more liquid [I]. The 0.3 mm gap and the layer lines are capillaries that will hold any leaked liquid along the pod's whole insertion depth [I]. |
| **Squeeze on the pod** | Yes. | Squeezing is a named leak cause [D]. Aluminium is rigid. The 0.4 mm PETG lip flexes, so a firm grip at the notch could press on the pod once it closes the 0.3 mm gap [I]. |
| **Heat to the pod** | Slightly. | Hand heat is a named cause [D]. PETG conducts heat far worse than aluminium, so it probably slows hand-warming of the headspace [I]. |
| **Venting the reservoir** | No. | Venting happens inside the pod, through the wick or the pod's own vent [D]. |
| **Condensation in the mouthpiece** | No. | It forms inside the pod's own cannula and outlet channels [D]. |
| **Orientation in storage** | No. | The user controls it. No JUUL source gives guidance. The wick sits under the liquid when the pod is upright, so an expanding headspace pushes liquid out (upright is the industry test's best case, not its worst) [I]. |

## 3. Shell changes, ranked by likely effect

| Rank | Change | Effect | Airflow trade-off |
|---|---|---|---|
| 1 | **Seal band that squeezes the rubber top**: a separate cavity size at the seal, starting at 13.9 × 5.9 mm (about 0.05 mm squeeze per side; audit finding 2). | Keeps leaked liquid and moist air out of the sensor, board and battery, which is the seal's stated purpose [D]. Gives the sensor its designed pressure signal, so weak puffs fire and there is less reason to draw harder [I]. | Removes the bypass through the body, so the draw returns toward stock. Test it with the audit's suction test. |
| 2 | **Top ledge as an axial stop for the internals, plus a bottom retainer** (audit finding 1). | Fixes the heights of the seal and contacts, so every pod seats at the same depth with the same contact preload and clicks fully. It also keeps the seal from being pushed down and away from the wall. | None. |
| 3 | **Keep the pod-bay gap (0.3 mm) and the notch as they are, and don't narrow the inlet.** | Avoids adding squeeze or inlet vacuum, both of which drive leaks [D/I]. This matches the user's fit requirement. | None; tightening would raise draw resistance. |
| 4 | **Stiffen the pod section against grip squeeze**: thicken the wall outward only (for example `pod_wall` 0.4 to 0.8 mm), leaving the inside unchanged. Alternatively, shorten the 0.4 mm zone. | Less finger force reaches the pod's tank [I]. The effect is likely small because the pod's own walls are stiff, and the cost is a less stock-like look. | None, since the inside is unchanged. |
| 5 | **Gutter at the seal**: let the ledge in rank 2 stand about 0.5 mm proud of the seal face around the perimeter, forming a shallow moat where the inlet channel ends. | Liquid running down the channel collects in a cup you can swab, instead of reaching the wall-and-seal joint [I]. It only works together with rank 1. | Small, as long as the moat stays clear of the contacts and of the pod's tank inlet hole. |
| 6 | **Smooth inner wall in the pod section**: fine layers (variable layer height in the top 25 mm), no seam on the narrow faces, and a small chamfer on the inner rim. | Fewer capillary grooves to hold nicotine, easier wiping, and less shaving or skewing of the pod on insertion [I]. It reduces the mess, not the leak. | None. |
| 7 | **Not recommended: a weep hole to the outside, or an absorbent pad in the pod bay.** | A hole is a second air inlet below the pod's channel: it changes the draw and the sensor signal, and puts nicotine on the fingers. A pad sheds fibres into the inlet stream (material-safety hazard 1). | Both change the airflow. |

A small part of the bumps' role: match the stock detent height (`bump_from_top`) so the pod clicks at full depth. That is covered by rank 2 and the user's existing measurement.

## 4. Habits that reduce leaks

All JUUL support advice below is from search snippets [S]. The rest is from US12256784B2 [D].

- Puff gently, and don't bite or squeeze the mouthpiece [S].
- Throw away partly used pods before flying [S]. Expect leaks after tunnels, altitude changes and humid storage [D/S].
- Don't warm the pod in your hand or a pocket, and don't take it straight from cold into warm [D].
- Don't squeeze the pod, or the shell's thin top [D/I].
- If liquid gets into the air path, remove the pod, tap it upside down on a dry tissue, and wipe it [S].
- Clean the pod's contacts and the inside of the device with a dry swab, or one damp with isopropyl alcohol with the excess squeezed out [S]. Wipe the printed shell at once, too (material-safety section 4).
- To store the device for a month or more, charge it and remove the pod [S].
- If a pod keeps leaking, save it and contact JUUL [S].

## Open questions

- Is the rubber top actually seal 115, and does it surround the pressure sensor's port? *Check:* look at the top of the internals for a small hole besides the two contacts.
- The stock aluminium shell's inside size at the seal is not known.
- Does the original JUULpod have any vent or overflow collector? No source found.

## Sources

- [US10709173B2](https://patents.google.com/patent/US10709173B2/en): inlet passage, notch, wick leakage limit, absorbent pads, detents. [D]
- [US12256784B2](https://patents.google.com/patent/US12256784B2/en): leak causes, venting, collector, seal 115. [D]
- [FDA TPL review of JUUL PMTAs, July 2025](https://www.accessdata.fda.gov/static/searchtobacco/7-10-25/Juul-TPL-Rev-Multiple-STNs.pdf), p. 70: adverse-event reports. [D]
- [iFixit JUUL teardown](https://www.ifixit.com/Teardown/Juul+Teardown/115957): "rubber top", magnet, plastic case. [D]
- JUUL support, all via snippets: [JUULpod Troubleshooting](https://support.juul.com/home/learn/faqs/juulpod-troubleshooting), [My JUULpod is leaking when I use it?](https://support.juul.ca/hc/en-ca/articles/360007462713-My-JUULpod-is-leaking-when-I-use-it-), [moisture in pack](https://support.juul.com/hc/en-us/articles/360023528973-There-was-some-moisture-on-the-inside-of-my-JUULpod-pack-What-should-I-do-), [airplane](https://support.juul.com/hc/en-us/articles/360023531233-Can-I-take-JUUL-on-an-airplane-), [lights up when not in use](https://support.juul.co.uk/hc/en-gb/articles/360006431373-My-JUUL-lights-up-and-creates-vapour-when-I-am-not-using-it-), [cleaning](https://support.juul.com/hc/en-us/articles/360023529113-How-to-clean-a-JUUL-Device-), [device basics](https://support.juul.com/home/learn/faqs/juul-device-basics). [S]
- [CORESTA abstract, "Determination of leakage in e-vaping products"](https://www.coresta.org/abstracts/determination-leakage-e-vaping-products-30253.html) (403 on fetch). [S]
