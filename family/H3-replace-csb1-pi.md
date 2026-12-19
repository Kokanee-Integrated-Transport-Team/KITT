# H3: Replace the EX-CSB1 and the Pi 5 (human task)

- State: open; buying needs the owner's yes
- Blocked by: H2 before anything is powered on the layout
- Last checkpoint: 2026-12-18 (Ron, task created)

## Scope

1. EX-CSB1: burnt. Replace it and any motor driver or shield that was on it.
2. Raspberry Pi 5: judged dead (red LED only). Replace it; check whether the NVMe adapter, fan and power supply survived before reusing them.
3. Decide with Q-011 and Q-012 whether GFCI, USB isolators and certified plug-in supplies are bought at the same time.
4. Record each replacement in `hardware/wiring/inventory.toml` by PR (a worker task; Ron writes the packet).

## Not yet known

The CSB1's last flashed build (Mom's notes were on the Pi; see H1) and the EX-RAIL sketch to reflash
on the new board (`kitt/ex-csb1/`). Flashing the new CSB1 needs the owner's yes in the session doing
it, after H2.

## Done means

Parts bought with the owner's yes, received, logged in the inventory, and not powered until H2 is closed.
