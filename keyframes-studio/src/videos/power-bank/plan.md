# ليش الباور بانك ممنوع بشنطة الطيارة؟

One idea: nobody fears the power bank, they fear it alone in the hold where no one can cool it.
Look: comic 3D (keyframes/07-comic-3d.md). Shots: `blender/power_bank.py`, timed from `voice.json`.

**Not finished.** `voice.json` holds estimated word times (`"estimated": true`). Still to do: record the voice
(`script.txt`, Rami `Ughw9ouHSYmmbRa0am9u`, eleven_v4: the user asked for a voice that is not the Damascene one),
put the real times in `voice.json`, render, mix, register in `registry.ts`, review.

Facts (read through search results of the official sites; the pages themselves are blocked from this environment):
- Power banks go in the cabin only, never in a checked bag; cabin crew and passengers can deal with smoke or fire there:
  FAA PackSafe "Lithium Batteries" and "Lithium Batteries in Baggage".
- Thermal runaway can follow damage, overheating, overcharging or a short circuit: FAA PackSafe.
- Put out the flame, then cool with water: FAA cabin crew guidance on battery fires (AC 120-80B).
- Halon in the hold puts down the flame but does not stop runaway passing from cell to cell: FAA Technical Center fire tests.
- Two per passenger, no recharging on board, since 27 March 2026: ICAO news release, Addendum 1 to Doc 9284.
- 100 Wh each, cover the ports or terminals: IATA passenger guidance on lithium batteries.
- 20,000 mAh x 3.7 V = 74 Wh.

Simplified: a model plane, not a real one; the hold's gas nozzles, the four-cell bank and the speed of the fire are drawn.
Airlines can be stricter than this (the caption says so).
