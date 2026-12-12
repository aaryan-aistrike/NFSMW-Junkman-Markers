# Unlimited Junkman Markers in NFS Most Wanted (2005) Career

How to give yourself unlimited Junkman (Unique Performance) markers in **Career mode** of *Need for Speed: Most Wanted* (2005, PC) by editing your save file. Tested in-game.

> **Always back up your save first.** Only edit while the game is **fully closed**. If the game is running, it will overwrite your edit the next time it saves.

---

## How it works

Career markers aren't stored as counts. The save holds a **list of 63 marker slots**, one marker per slot. To get "unlimited" markers, fill every slot with Junkman marker types, and refill them whenever you've used them up.

### Save location
```
%USERPROFILE%\Documents\NFS Most Wanted\<ProfileName>\<ProfileName>
```

### Save format (PC)
| Offset | Size | Contents |
|---|---|---|
| `0x00` | 4 | Magic `20CM` |
| `0x34` | … | Save data |
| end − 16 | 16 | **MD5 of bytes `0x34` up to end − 16** |

The game rejects a save whose MD5 doesn't match, so recompute it after every edit.

### Marker list
- **Location:** `0x5738` to `0x5A2B`, 63 slots of 12 bytes each.
- **Slot layout:**
  ```
  00 TT 00 00   00 00 00 00   00 01 00 00      TT = marker type
  ```
- **Empty slot:** 12 zero bytes. Using a marker in-game zeroes its slot.
- **Quantity:** the `01` byte is **not** a quantity. Setting it higher does nothing, because the game counts slots.

### Marker types
| Type | Marker | Status |
|---|---|---|
| `0x01` | Junkman (brakes or nitrous) | ✅ works in-game, exact part unconfirmed |
| `0x02` | Junkman Engine | ✅ confirmed |
| `0x03` | Junkman (brakes or nitrous) | ✅ works in-game, exact part unconfirmed |
| `0x04` | Junkman Transmission | ✅ confirmed |
| `0x05` | Junkman Suspension | ✅ confirmed |
| `0x06` | Junkman (tires or turbo) | ✅ works in-game, exact part unconfirmed |
| `0x07` | Junkman (tires or turbo) | ✅ works in-game, exact part unconfirmed |
| `0x08`–`0x15` | Visual markers (body kits, spoilers, roof scoops, etc.) | unmapped |

---

## Steps

1. **Close the game completely.** Make sure `speed.exe` isn't running.
2. **Back up** your profile folder.
3. Run:
   ```
   python tools/refill_markers.py "%USERPROFILE%\Documents\NFS Most Wanted\<Profile>\<Profile>"
   ```
   This fills all 63 slots with 9 of each Junkman type (`0x01`–`0x07`) and fixes the MD5. It writes a `.bak` copy of the save first.
4. Start the game, load the profile and check the marker screen.
5. When you run out, close the game and run step 3 again.

> ⚠️ Filling all 63 slots **deletes your visual markers**. Keep the backup if you want them back.

### Doing it by hand
1. In a hex editor, write `00 TT 00 00 00 00 00 00 00 01 00 00` into each slot between `0x5738` and `0x5A2B`.
2. Run `python tools/fix_checksum.py <save>`.

## Which car to spend markers on
See [CAR_ANALYSIS.md](CAR_ANALYSIS.md) for every car's hidden stats, the per-car upgrade profiles, and which cars have unfair advantages.

## Tools
- `tools/refill_markers.py`: fills every slot with Junkman markers and fixes the checksum. Run it with `--types 2,4,5` to use only certain types.
- `tools/fix_checksum.py`: recomputes the save's MD5. Run it with `--check` to only verify.

## Notes
- Offsets were found on a PC save of a 2026 Black Edition install. They may differ on other versions, so check that `0x5738` holds 12-byte records like the layout above before editing.
- For single-player use on a copy of the game you own. Not affiliated with EA.
