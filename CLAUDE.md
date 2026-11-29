# printlab

Parametric, agent-designed functional parts for a Bambu Lab X1C. Vocabulary is in `GLOSSARY.md`; decisions are in `docs/adr/`; research and prior art are in `docs/research/`.

## Hard rules

- **Never write G-code, slicer project files, or printer or filament presets by hand.** Agents produce CAD (STEP, STL, a PNG preview) and may write process presets in `presets/` (ADR 0002). A sliced file comes only from printlab's own slicing step, on request (ADR 0004). Sending anything to the printer is always the user's.
- **Every dimension is a named parameter** in the part's `Params` dataclass. No magic numbers in `build()`.
- **Test first.** Write the part's `test_model.py` assertions (hole sizes, fit, solid count) before the geometry.
- **Every part has `parts/<name>/print.md`:** the preset to import, filament, plate, orientation, print-dialog options, expected grams and time. Whenever a part is ready to print, repeat it in chat.
- A part is done when `uv run pytest` passes, `uv run printlab build <part>` succeeds, and the user has looked at `out/<part>.png`.

## Layout

```
parts/<name>/model.py       Params dataclass + build(params) -> Part
parts/<name>/test_model.py  assertions for this part (TDD)
parts/<name>/out/           exported STEP, STL, PNG; committed
parts/<name>/print.md       how to print it
presets/<name>.json          Bambu Studio process presets (ADR 0002)
src/printlab/checks.py        check_part(): one valid solid that fits the X1C; hole_diameters()
src/printlab/export.py        export_part(): STEP round-trip check, watertight STL, preview
```

Add a helper to `src/printlab/` only once a second part needs it.

## Commands

- `uv run pytest`: all tests
- `uv run printlab build <part>`: check and export
- `uv run printlab list`: list parts

## Design rules

- Material: PETG or ASA for parts that see heat (car, sun, hot water) or constant load; PLA is fine otherwise. PLA softens at about 55 °C and creeps under load.
- Filament on hand: OVERTURE High Speed PETG, 1.75 mm, Transparent (TDS V5.2). Treat 60 °C as its limit; data in `docs/research/overture-hs-petg.md`.
- Minimum wall 1.2 mm for load-bearing parts.
- Use the least filament that keeps full strength: remove material only where no load runs, and orient parts to print without supports.
- Orient snap-fit beams so they bend within the layer plane, never across layer lines.
- FDM holes print undersize. Use the measured offsets from the `hole-gauge` part once it has been printed; until then, add a 0.2 mm clearance.
- Check every number taken from elsewhere against `docs/research/prior-art/`. The table in `3dp-mcp-server.md` lists values known to be wrong.

## The build123d MCP server (`.mcp.json`)

- Register shapes with `show(part, "name")` so its tools can see them.
- `install_skill` is denied in `.claude/settings.json`; leave it denied.
- Its sandbox is not a security boundary, and its tip-over check gives false positives on clamps.
- Use it to explore and measure. The part's source of truth is always `parts/<name>/model.py`.
