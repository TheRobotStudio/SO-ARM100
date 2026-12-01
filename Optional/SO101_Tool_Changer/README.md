# SO-101 Tool Changer

<img src="so101_tool_changer.png" alt="SO-101 tool changer with the FR1 fin-ray gripper sitting in the dock" width="500">

This is a passive 3D printed tool changer I made for the SO-101 follower arm. There's a master on the wrist (it replaces the stock gripper body and reuses the gripper servo), a coupler on each tool and a dock that sits on the bench. The tool is held on with a twist-lock, where three pins on the tool coupler sit in three steel V-seats on the master and a 45 degree wrist roll drives them in, with three spring plungers with steel balls pushing the tool plate back along the way. The coupler is the same on every tool, so it can be used as a base for other tools.

On Nov 2 the arm ran 100 scripted pick and put-back cycles with one tool, in one run at a known dock position: 100/100. This was all on one SO-101 with a scripted controller, and the cycle paths are taught for one dock position on one bench, so they have to be re-taught on a different setup.

The full build notes, BOM, cycle code and the raw data from the 100 cycle run are in the source repository: [github.com/chaseab/so101-toolchanger](https://github.com/chaseab/so101-toolchanger). The printable parts (plus the FR1 fin-ray gripper I built for it) are also on [Printables](https://www.printables.com/model/1936793-so-101-tool-changer-twist-lock-master-dock-and-fr1).

## Printing Instructions
All parts were printed on a Bambu P1S with a 0.4 mm nozzle on a textured PEI plate at 0.2 mm layers. The PLA parts are 4 walls and 40 % gyroid (220 / 55 C), the two TPU pads are 3 walls and 100 % infill (225 / 35 C) and the R1 dock kit (cradle columns and stop pads) is 3 walls and 20 % gyroid. No supports are needed except on the coupler plate (tree, build plate only).

The STLs are saved in the assembled position, not lying on the bed, so orient them like this before slicing ("as saved" = the file's +Z up, "flip" = upside down, 180 degrees about X).

| File | Material | Qty | On the bed |
|------|----------|-----|------------|
| Master_Hub.stl | PLA | 1 | as saved (horn face up) |
| Master_Cage.stl | PLA | 1 | as saved |
| Master_Strap.stl | PLA | 1 | as saved (flat) |
| Master_Carrier.stl | PLA | 1 | flip |
| Master_Ring.stl | PLA | 1 | as saved, pause after the layer at Z 6.0 mm and drop 6 of the dowels into the V slots (or glue them in afterwards with CA gel) |
| Master_Skirt.stl | PLA | 1 | as saved |
| Master_Plunger.stl | PLA | 3 | flip (head down), I printed 3 spares with them since small parts print better together |
| Master_Back_Pad_TPU.stl | TPU | 1 | flip |
| Master_Far_Pad_TPU.stl | TPU | 1 | flip |
| Coupler_Plate.stl | PLA | 1 per tool | as saved, tree supports on the build plate only |
| Coupler_Rotor.stl | PLA | 1 per tool | as saved |
| Coupler_Shaft.stl | PLA | 1 per tool | flip |
| Dock_Post.stl | PLA | 1 | as saved (foot down), it's 140 mm tall so use an outer brim |
| Dock_Frame.stl | PLA | 1 | as saved |
| Dock_Bar_Front.stl | PLA | 1 | flip |
| Dock_Bar_Back.stl | PLA | 1 | flip |
| Dock_R1_Cradle_Column_L.stl | PLA | 1 | as saved |
| Dock_R1_Cradle_Column_R.stl | PLA | 1 | as saved |
| Dock_R1_Stop_Pad.stl | PLA | 2 | on its edge (90 degrees about Y) |

That comes out to 19 printed parts (22 pieces), about 646 g of filament, mostly PLA with the two small TPU pads. The tool body itself (the part with the neck that holds the magnet and the four inserts) is whatever tool you build, and the FR1 gripper is the built example in the source repository.

## Additional Hardware
| Name | Qty |
|------|-----|
| SO-101 follower arm (the gripper servo moves into the master's cage) | 1 |
| Steel dowel pin, 3 x 12 mm | 9 |
| N52 magnet, 6 x 3 mm | 1 |
| Chrome steel ball, 5/32 in | 3 |
| Compression spring, 5 mm OD x 0.7 mm wire x 10 mm free | 3 |
| M3 heat-set insert (about 5.7 mm long, 4.0 mm hole) | 15 |
| M3 x 10 countersunk screw | 8 |
| M3 button-head screw (4x M3x6, 5x M3x8, 4x M3x5) | 13 |
| M3 x 40 socket head screw | 2 |
| Double-sided tape (2 discs 10 mm, 2 strips 23.6 x 14.8 mm, 0.4 mm thick) | 1 |
| C-clamp for the dock frame | 1-2 |
| PTFE grease and CA gel | 1 |

The full BOM with part links and the assembly steps are in the [source repository](https://github.com/chaseab/so101-toolchanger/blob/main/docs/BOM.md). Some of the BOM links may be affiliate links.

## License
The files in this folder are from [github.com/chaseab/so101-toolchanger](https://github.com/chaseab/so101-toolchanger) (the source location). The hardware files (STL) are CERN-OHL-W-2.0 and the photo is CC BY 4.0. If you build or adapt this, please credit Chase Bonfiglio / Logic Frame Co and link back to the repo.
