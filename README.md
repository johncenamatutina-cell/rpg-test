# 2D RPG Starter (Godot)

This workspace contains a Godot 4 starter project for a 2D RPG with basic systems implemented:

- Movement (WASD + arrow keys)
- Inventory with 20 slots and 5 quick-slots
- Item pickups and drag/drop inventory UI
- NPC interaction and branching dialogue
- Special abilities (mana cost) and enemy damage behavior
- Needs (hunger/thirst) with hunger damage over time

## Setup

1. Install Godot 4.
2. Open the project at `c:\coding a game\project.godot` in Godot.
3. Open `scenes/main.tscn` and press Play.

## Local tools

- Generate placeholder icons (optional):

```bash
pip install -r requirements.txt
python tools/generate_icons.py
```

## Controls

- Move: `W,A,S,D` or Arrow keys
- Interact: `E`
- Drop: `Q`
- Toggle inventory: `T`
- Quick slots: `1`–`5` to select; Right-click to use selected quick-slot item
- Specials: `F` (base), `C` (tier1), `V` (tier2), `G` (tier3)

## Files of interest

- `scenes/main.tscn` — main scene containing the hero, enemy, pickups, UI
- `src/hero.gd` — hero logic: movement, inventory API, hunger/thirst, specials
- `src/enemy.gd` — enemy logic: follow and level-based damage
- `src/inventory_ui.gd` + `scenes/inventory.tscn` — inventory UI with drag/drop and quick slots
- `src/dialogue_ui.gd` + `scenes/dialogue_panel.tscn` — dialogue panel with choices
- `tools/generate_icons.py` — small script to generate placeholder icons in `assets/icons`

## Notes

- The project uses generated placeholder icons if you run the generator; otherwise colored textures are used.
- Godot editor can be used to tweak input mappings, scene layout, and visuals.

## Next development ideas

- Add a `TileMap` and world tileset
- Save/load system for player inventory and stats
- Combat animations, sound effects, and particle VFX
- Quest and NPC systems with persistent state

If you want, I can continue implementing any of the next ideas directly.
