# Parallel Linkage Gripper (SO-101)

A linkage-based parallel gripper for the SO-101 follower arm. It replaces the printed rack-and-pinion parallel designs, whose teeth tend to shear or misalign under load. Rigid PLA linkages drive two fingers along a rail, with TPU fingertips for compliance and optional grip tape for friction. It is a prismatic gripper with 35 mm of travel, driven by the standard STS3215 gripper motor, so it works with LeRobot as the normal SO-101 gripper (just recalibrate the gripper range). An integrated mount holds a U20CAM-1080p-1 wrist camera.

<img src="parallel_linkage_gripper.png" alt="Parallel linkage gripper with wrist camera mount" width="360">

Open-sourced as part of the paper *Fixate: Gaze-Only Imitation Learning with Attention-Aware Supervisory Control for Assistive Bimanual Robotic Manipulation* (IEEE Robotics and Automation Letters, 2026), where it is used on both arms of a bimanual SO-101 platform.

STEP files, step-by-step assembly instructions and assembly videos are in the source repository:
**[github.com/ReubenOB/Lerobot_Parallel_Gripper](https://github.com/ReubenOB/Lerobot_Parallel_Gripper)**

STL files for printing are in [`stl/`](stl). `all_pla_parts.stl` and `all_tpu_parts.stl` hold all parts of each material on one plate.

## Bill of Materials
### Parts to Print
| Name | Material | Qty |
|------|----------|-----|
|motor_frame_base.stl|PLA|1|
|motor_frame_lid.stl|PLA|1|
|Camera_Mount.stl|PLA|1|
|camera_back_lid.stl|PLA|1|
|drive_arm.stl|PLA|1|
|link.stl|PLA|2|
|gripper_rail.stl|PLA|1|
|finger_base.stl|PLA|2|
|finger.stl|PLA|2|
|fingerpad.stl|TPU|2|

### Additional Hardware
| Name | Qty |
|------|-----|
|STS3215-12V (1 / 147) motor|1|
|U20CAM-1080p-1|1|
|M2x6mm tapping screw|4     |
|M2.5x10mm bolt|4|
|M2.5x6mm flat head bolt|2|
|M2.5 nut|8|
|M3x6mm pan head bolt|10    |
|M3 nut      |6     |
|M3x8mm bolt      |2     |
|M3x8mm flat head bolt      |4     |
|M3x12mm bolt      |8|
|M3x16mm bolt      |2     |
|Grease (optional)|1|

NOTE: 
- The M2x6mm tapping screws and M3x6mm pan head bolts come with the motors of the Lerobot. 
- The Grease reduce friction and ware between the gripper_rail and finger_base.

## Citation

```bibtex
@article{obrien2026fixate,
  title   = {Fixate: Gaze-Only Imitation Learning with Attention-Aware Supervisory
             Control for Assistive Bimanual Robotic Manipulation},
  author  = {O'Brien, Reuben and de Lange, Rudy De-Xin and Gao, Geng and
             Liarokapis, Minas and Aragon-Camarasa, Gerardo and Gerez, Lucas},
  journal = {IEEE Robotics and Automation Letters},
  year    = {2026}
}
```
