# Support-Free Follower Arms (SO-100 / SO-101)

Modified follower arm parts that print without support material.

> [!WARNING]
> **Not test-printed yet.** These parts were checked in the slicer and in CAD only, with no strength analysis. Print `Wrist_Pitch_Body_SF` and `Wrist_Pitch_Ear_SF` first to check the fit.

<img src="comparison_so101.png" alt="Original SO-101 on the left, support-free version on the right" width="500">

*SO-101: original on the left, support-free on the right.*

## Files

| | SO-100 | SO-101 |
|---|---|---|
| Bambu Studio project, all parts on one plate | [3MF](SO100/SO100_Support_Free_H2S.3mf) | [3MF](SO101/SO101_Support_Free_H2S.3mf) |
| Separate parts, already in print orientation | [STL](SO100/stl) | [STL](SO101/stl) |
| Printed parts | 14 | 12 |
| Slicer estimate | about 310 g, 9.7 h | about 303 g, 9.3 h |

Parts ending in `_SF` were changed. The leader arms are not included. STEP assemblies are in [so-arm-support-free](https://github.com/darkninja582/so-arm-support-free).

## Printing

- Keep the parts in the orientation provided (don't use auto-orient) and turn supports **off**.
- The 3MF projects are set up for a Bambu Lab H2S: 0.4 mm nozzle, 0.2 mm layers, PLA, 2 walls, 15% infill. A smaller bed will need several plates.
- For the SO-100, print `Motor_clip_x2.stl` twice.

## What changed

- **Wrist pitch part:** split into a body and an ear.
- **Arm links and brackets:** some rounded bottom edges squared off or chamfered, and some holes given peaked roofs.
- **SO-100 jaws:** a sloped ridge added under each finger.
- **SO-101 cable hooks:** slanted openings that still have a lip to hold the cable.
- **SO-101 controller plate:** held on two sides instead of three.

## Assembly differences

- **Wrist:** join the two pieces with their printed pegs and **two extra M3x10 screws**, which cut their own thread in the plastic.
- **SO-101 wrist ear:** the lower ear is thicker, so its four screws sit about 14 mm deep. Use a long, thin screwdriver. The cable under it needs a slightly different path.
- **SO-101 wrist roll:** loses about 5° of travel at one end. The other joints keep the original travel in the CAD check.
- **SO-100 movement:** collisions were only checked in the folded pose. Move the arm through its full range by hand before powering it.
