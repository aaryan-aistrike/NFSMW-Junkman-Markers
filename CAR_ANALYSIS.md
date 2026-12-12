# Car Balance & Unfair Advantages in NFS Most Wanted (2005)

A review of every player car's hidden stats, decoded straight from the game's `GLOBAL\attributes.bin` (PC, Black Edition). It answers one question: **are some cars unfairly better than others?**

> **Short answer:** Yes. A few cars carry hidden grip and stability bonuses, and the upgrade system is tuned **per car**, so cheap cars gain far more than supercars and fully upgraded cars end up close together. Every value below is read from the game files. The km/h estimates are the one exception (see *Method*).

---

## 1. How upgrades really work: the `_top` profiles

Every upgradable car has a hidden **maxed-out profile** in the game data, named `<car>_top` (`gti_top`, `carreragt_top`, `gallardo_top` and so on). This profile holds its own engine, gearbox, tyre and chassis data. Performance upgrades move the car from its stock stats toward this profile.

What that means:
- **Upgrade gains differ hugely between cars.** The Cobalt SS gains **+201%** horsepower, while the Murciélago gains only **+12%**.
- **Upgrades change gearing.** Each `_top` profile has its own gearbox, which raises most cars' gearing limit to about 430–455 km/h.
- **Junkman parts are the only shared bonus.** One global table gives every car the same multipliers: torque ×1.1, drag ×0.9, grip ×1.1 and so on.
- **Some cars have no `_top` profile** (M3 GTR, 911 GT2, SL65, Camaro, Monaro, Corvette C6.R). Performance upgrades likely do little or nothing for them. Untested in-game.

## 2. The cars with real advantages

| Car | Advantage |
|---|---|
| **BMW M3 GTR** (race-spec entry `bmwm3gtre46`) | **633 hp, 1,300 kg, 1.2× hidden grip** and the strongest stability assist in the game, all stock. The best car without upgrades. |
| **Porsche Carrera GT** (maxed) | **750 hp**, the best power-to-weight of any car (**536 hp/tonne**), plus 1.19× grip. Fastest acceleration, though high drag (0.42) caps its top speed. |
| **Ford GT** (maxed) | **1.25× grip**, the highest in the game, so the best cornering. Its `_top` profile raises drag from 0.29 to 0.39, so it's not a top-speed car. |
| **Ford Mustang GT** (maxed) | 300 → **621 hp** with 1.2× grip. The biggest winner among cheap cars. |
| **Lotus Elise** | **861 kg**, by far the lightest car, with low drag (0.26). |

### Hidden stock grip bonuses
Most cars have a grip scale of **1.0**. These get more out of the box:

| Car | Grip scale |
|---|---|
| BMW M3 GTR (race-spec) | 1.20 |
| Dodge Viper SRT-10 | 1.15 |
| Mercedes SLR McLaren | 1.14 |
| Lamborghini Murciélago | 1.10 |
| Corvette C6.R / Mercedes SL65 | 1.07 |

### Stability assist ("yaw control")
This setting controls how much the game automatically steadies the car at speed. Higher values make a car easier to drive.
- **Most help:** M3 GTR race-spec, Corvette C6.R, SL65 and Murciélago (up to 1.2–1.25).
- **Least help:** the **Carrera GT** (0–0.2), along with the **fastest steering in the game** (1.12). That's why it feels twitchy. Also low: the RX-7 (≤0.08), Camaro and Monaro (0), Mustang (0.2) and Evo VIII (0.15).

## 3. Stock vs maxed: all upgradable cars

Sorted by estimated maxed top speed. hp is calculated from each car's torque curve (in lb-ft). "Limit" is the gearing limit at the rev limit in top gear.

| Car | hp stock | hp maxed | Gain | Grip stock → maxed | Limit stock → maxed (km/h) | Drag maxed | Mass (kg) | hp/tonne maxed | Est. top speed maxed* |
|---|---|---|---|---|---|---|---|---|---|
| BMW M3 GTR (race) | 633 | 633 | — | 1.20 → 1.20 | 436 → 436 | 0.32 | 1300 | 487 | ~383 |
| Mustang GT | 300 | 621 | +107% | 1.00 → 1.20 | 385 → 440 | 0.34 | 1568 | 396 | ~372 |
| Corvette C6.R | 537 | 537 | — | 1.07 → 1.07 | 439 → 439 | 0.30 | 1300 | 413 | ~370 |
| Carrera GT | 591 | 750 | +27% | 1.00 → 1.19 | 390 → 434 | 0.42 | 1400 | 536 | ~370 |
| SL500 | 302 | 648 | +115% | 1.00 → 1.00 | 398 → 455 | 0.38 | 1590 | 408 | ~365 |
| Viper | 500 | 589 | +18% | 1.15 → 1.10 | 593 → 453 | 0.35 | 1550 | 380 | ~363 |
| Cayman S | 330 | 531 | +61% | 1.00 → 1.07 | 359 → 440 | 0.32 | 1345 | 395 | ~361 |
| 911 Turbo S | 394 | 596 | +51% | 1.00 → 1.16 | 436 → 434 | 0.36 | 1590 | 375 | ~361 |
| Gallardo | 446 | 656 | +47% | 1.00 → 1.15 | 355 → 436 | 0.40 | 1614 | 407 | ~360 |
| Clio V6 | 256 | 576 | +125% | 1.00 → 1.08 | 350 → 430 | 0.36 | 1402 | 411 | ~357 |
| A4 | 248 | 555 | +124% | 1.00 → 1.02 | 343 → 448 | 0.35 | 1579 | 351 | ~356 |
| Golf GTI | 204 | 553 | +171% | 1.00 → 1.07 | 318 → 441 | 0.35 | 1328 | 416 | ~355 |
| TT | 289 | 612 | +112% | 1.00 → 1.00 | 350 → 433 | 0.39 | 1523 | 402 | ~355 |
| Murciélago | 583 | 653 | +12% | 1.10 → 1.11 | 407 → 446 | 0.42 | 1653 | 395 | ~353 |
| Elise | 211 | 400 | +90% | 1.00 → 1.00 | 341 → 416 | 0.26 | 861 | 465 | ~352 |
| CTS | 290 | 597 | +106% | 1.00 → 1.00 | 340 → 438 | 0.39 | 1595 | 374 | ~352 |
| Corvette C6 | 400 | 575 | +44% | 1.00 → 1.15 | 381 → 444 | 0.38 | 1470 | 391 | ~350 |
| 911 Carrera S | 356 | 534 | +50% | 1.00 → 1.10 | 366 → 434 | 0.37 | 1423 | 375 | ~345 |
| Eclipse GT | 264 | 573 | +117% | 1.00 → 1.07 | 342 → 438 | 0.40 | 1578 | 363 | ~344 |
| RX-8 | 286 | 596 | +109% | 1.00 → 1.00 | 333 → 423 | 0.42 | 1631 | 365 | ~343 |
| CLK500 | 301 | 566 | +88% | 1.00 → 1.00 | 367 → 444 | 0.40 | 1629 | 348 | ~343 |
| SL65 | 523 | 523 | — | 1.07 → 1.07 | 389 → 389 | 0.37 | 1950 | 268 | ~342 |
| Punto | 176 | 448 | +155% | 1.00 → 1.00 | 306 → 438 | 0.32 | 1100 | 408 | ~341 |
| Ford GT | 456 | 545 | +20% | 1.00 → 1.25 | 491 → 450 | 0.39 | 1545 | 353 | ~341 |
| Cobalt SS | 186 | 558 | +201% | 1.00 → 1.02 | 320 → 433 | 0.40 | 1273 | 439 | ~341 |
| RX-7 | 276 | 459 | +66% | 1.00 → 1.00 | 363 → 431 | 0.33 | 1280 | 359 | ~341 |
| A3 | 263 | 543 | +107% | 1.00 → 1.00 | 333 → 432 | 0.40 | 1495 | 363 | ~338 |
| Supra | 232 | 539 | +133% | 1.00 → 1.10 | 347 → 433 | 0.40 | 1593 | 338 | ~337 |
| SLR McLaren | 519 | 594 | +14% | 1.14 → 1.20 | 391 → 437 | 0.45 | 1700 | 349 | ~335 |
| Lancer Evo VIII | 251 | 512 | +104% | 1.00 → 1.06 | 350 → 439 | 0.39 | 1483 | 345 | ~334 |
| IS300 | 235 | 511 | +117% | 1.00 → 1.12 | 310 → 434 | 0.39 | 1547 | 331 | ~334 |
| DB9 | 450 | 588 | +31% | 1.00 → 1.01 | 362 → 441 | 0.45 | 1710 | 344 | ~334 |
| BMW M3 GTR (street) | 412 | 412 | — | 1.00 → 1.00 | 338 → 338 | 0.32 | 1350 | 305 | ~332 |
| GTO | 333 | 515 | +55% | 1.00 → 1.10 | 374 → 429 | 0.40 | 1693 | 304 | ~332 |
| 911 GT2 | 431 | 431 | — | 1.00 → 1.00 | 366 → 366 | 0.34 | 1440 | 299 | ~330 |
| Camaro SS | 293 | 293 | — | 1.00 → 1.00 | 333 → 333 | 0.35 | 1386 | 212 | ~288 |
| Monaro VXR | 303 | 303 | — | 1.00 → 1.00 | 466 → 466 | 0.43 | 1693 | 179 | ~273 |

"—" means no `_top` profile was found for that car.

\* **Estimated top speed** = where engine power equals aerodynamic drag, assuming 2 m² frontal area, sea-level air density and no drivetrain loss. The game's real drag formula is in `speed.exe` and wasn't decoded, so use these figures to **rank** cars, not as exact speeds. It also excludes Junkman bonuses (+10% torque, −10% drag), which help every car about equally.

## 4. Takeaways
- **Best stock car:** BMW M3 GTR (race-spec). It's strong in every area with no upgrades needed.
- **Best maxed accelerator:** Carrera GT, if you can handle its low stability assist.
- **Best maxed cornering:** Ford GT (1.25× grip).
- **Best value to max:** Mustang GT, Golf GTI, Cobalt SS and Clio. They gain 100–200% horsepower and finish near the supercars.
- **Worst to upgrade:** cars without a `_top` profile (Camaro, Monaro, 911 GT2, M3 GTR street, SL65).
- **Balance verdict:** the upgrade system deliberately evens out the tiers. The real unfair advantages are the **hidden grip and stability values**, and the race-spec M3 GTR's stock spec.

## Method
- **Decoding:** `GLOBAL\attributes.bin` is an EA VLT database. Field and collection names are stored as Bob Jenkins lookup2 hashes (init `0xABCDEF00`). Names were confirmed by hashing candidates (`TORQUE`, `GRIP_SCALE`, `DRAG_COEFFICIENT`, `gti_top` and so on) and matching.
- **Checks:** decoded values were compared with the real cars, for example the Murciélago's gear ratios, its 335/30R18 rear tyres and its 479 lb-ft of torque.
- **Fields used:**
  - engine: `TORQUE` curve, `MAX_RPM`, `RED_LINE`
  - transmission: `GEAR_RATIO`, `FINAL_GEAR`
  - tires: `GRIP_SCALE`, `STATIC_GRIP`, `YAW_CONTROL`, `STEERING`, sizes
  - chassis: `DRAG_COEFFICIENT`
  - `MASS`
