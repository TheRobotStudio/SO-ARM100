# Simulation Models for SO100 and SO101

This folder contains simulation files for the **SO100** and **SO101**.

## SO100

- Contains a **URDF** file and its **MJCF** (MuJoCo) counterpart for the SO100 robot.
- To visualize the **URDF**, you can use [rerun](https://www.rerun.io/) along with the [URDF visualizer plugin](https://github.com/rerun-io/rerun-loader-python-example-urdf#installing-the-plugin)

<img src="../media/so100_urdf.png" alt="SO100" width="40%">

```bash
rerun Simulation/SO100/so100.urdf
```

- `so100.xml` describes the same links, joint frames, joint ranges, inertials and meshes as `so100.urdf`, so the zero pose is the folded rest pose of the URDF (not LeRobot's middle-of-range calibration). Its joint and actuator parameters are the STS3215 values of the SO101 MJCF files, and `scene.xml` adds a floor and lights, as for the SO101.
- Unlike the URDF, the MJCF gives both jaws collision geometry. The fixed jaw uses two convex parts (`assets/Fixed_Jaw_Collision_*.stl`, a convex decomposition of `Fixed_Jaw.stl` made with [CoACD](https://github.com/SarahWeiii/CoACD)), as the convex hull of the whole part would fill the gap between the jaws.

```bash
python -m mujoco.viewer --mjcf=Simulation/SO100/scene.xml
```

## SO101

- Contains both **URDF** and **MJCF** (MuJoCo) files for simulation.
- To visualize the **URDF** files, you can use [rerun](https://www.rerun.io/) along with the [URDF visualizer plugin](https://github.com/rerun-io/rerun-loader-python-example-urdf#installing-the-plugin)

```bash
rerun Simulation/SO101/so101_new_calib.urdf
rerun Simulation/SO101/so101_old_calib.urdf
```

- For more details on:
  - The differences between the **old** and **new calibration** URDFs.
  - How the **MJCF** file was generated from the CAD model.

👉 See the file [`Simulation/SO101/README.md`](SO101/README.md).

## Checking the MuJoCo models

`check_mjcf.py` checks that each follower MJCF file compiles, has the six LeRobot joints with one position actuator each, matches the URDF of the same name (joint frames, axes and ranges), has no interpenetrating links at the zero and mid-range poses, and that its actuators hold a pose under gravity and reach 10% and 90% of each joint's range.

```bash
pip install mujoco numpy
python Simulation/check_mjcf.py              # all follower models
python Simulation/check_mjcf.py Simulation/SO100/so100.xml
```
