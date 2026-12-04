"""Check that the SO-100/SO-101 MuJoCo (MJCF) models load and simulate sensibly.

Usage (needs `pip install mujoco numpy`):

    python Simulation/check_mjcf.py                       # all follower MJCF files
    python Simulation/check_mjcf.py Simulation/SO100/so100.xml

For each file it checks that:
  - the model compiles (all meshes are found) and its `scene.xml`, if any, compiles too;
  - it has the six LeRobot follower joints, each driven by one position actuator whose
    control range lies inside the joint range;
  - the joint frames, axes and ranges match the URDF with the same name, if there is one;
  - no two robot bodies interpenetrate by more than 1 mm at the zero and mid-range poses;
  - the actuators hold the mid-range pose under gravity and move each joint to 10% and
    90% of its range (others at mid-range), without simulation warnings.

Exits with a non-zero status if any check fails.
"""

import argparse
import sys
from pathlib import Path

import mujoco
import numpy as np

SIMULATION_DIR = Path(__file__).resolve().parent
DEFAULT_MODELS = [
    "SO100/so100.xml",
    "SO101/so101_new_calib.xml",
    "SO101/so101_old_calib.xml",
    "SO101/so101_new_calib_camera.xml",
]
JOINTS = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper"]

PENETRATION_TOL = 1e-3  # m
URDF_TOL = 1e-4  # m (anchors), rad (ranges; the files round control ranges to 5 decimals)
TRACKING_TOL = 0.05  # rad
SETTLE_TIME = 2.0  # s


def check_actuators(model):
    names = [model.joint(i).name for i in range(model.njnt)]
    if names != JOINTS:
        return [f"joints are {names}, expected {JOINTS}"]
    errors = []
    for name in JOINTS:
        joint = model.joint(name)
        acts = [i for i in range(model.nu) if model.actuator_trnid[i, 0] == joint.id]
        if len(acts) != 1:
            errors.append(f"{name}: driven by {len(acts)} actuators, expected 1")
            continue
        lo, hi = model.actuator_ctrlrange[acts[0]]
        jlo, jhi = joint.range
        if not model.actuator_ctrllimited[acts[0]] or lo < jlo - URDF_TOL or hi > jhi + URDF_TOL:
            errors.append(f"{name}: ctrlrange [{lo:.4f}, {hi:.4f}] not inside joint range [{jlo:.4f}, {jhi:.4f}]")
    return errors


def check_urdf(model, urdf_path, rng):
    urdf = mujoco.MjModel.from_xml_path(str(urdf_path))
    if [urdf.joint(i).name for i in range(urdf.njnt)] != JOINTS:
        return [f"{urdf_path.name}: joint names differ from the MJCF"]
    errors = []
    for name in JOINTS:
        if not np.allclose(model.joint(name).range, urdf.joint(name).range, atol=URDF_TOL):
            errors.append(f"{name}: range {model.joint(name).range} differs from URDF {urdf.joint(name).range}")
    data, urdf_data = mujoco.MjData(model), mujoco.MjData(urdf)
    for _ in range(20):
        q = [rng.uniform(*model.joint(name).range) for name in JOINTS]
        for m, d in ((model, data), (urdf, urdf_data)):
            d.qpos[[m.jnt_qposadr[m.joint(name).id] for name in JOINTS]] = q
            mujoco.mj_kinematics(m, d)
        for name in JOINTS:
            i, j = model.joint(name).id, urdf.joint(name).id
            offset = np.linalg.norm(data.xanchor[i] - urdf_data.xanchor[j])
            if offset > URDF_TOL or np.dot(data.xaxis[i], urdf_data.xaxis[j]) < 1 - 1e-6:
                errors.append(
                    f"{name}: frame differs from {urdf_path.name} by {offset * 1000:.2f} mm at q={np.round(q, 3)}"
                )
                return errors
    return errors


def self_collisions(model, data):
    pairs = set()
    for contact in data.contact[: data.ncon]:
        b1, b2 = model.geom_bodyid[contact.geom1], model.geom_bodyid[contact.geom2]
        if b1 != 0 and b2 != 0 and contact.dist < -PENETRATION_TOL:
            pairs.add(f"{model.body(b1).name}/{model.body(b2).name} ({contact.dist * 1000:.1f} mm)")
    return sorted(pairs)


def simulate(model, data, acts, qadr, start, target):
    mujoco.mj_resetData(model, data)
    data.qpos[qadr] = start
    data.ctrl[acts] = target
    for _ in range(int(SETTLE_TIME / model.opt.timestep)):
        mujoco.mj_step(model, data)
    if not np.all(np.isfinite(data.qpos)) or any(w.number for w in data.warning):
        return None
    return data.qpos[qadr] - target


def check_dynamics(model):
    data = mujoco.MjData(model)
    acts = [next(i for i in range(model.nu) if model.actuator_trnid[i, 0] == model.joint(n).id) for n in JOINTS]
    qadr = [model.jnt_qposadr[model.joint(n).id] for n in JOINTS]
    lo, hi = model.actuator_ctrlrange[acts].T
    mid = (lo + hi) / 2
    errors = []
    for label, pose in (("zero", np.zeros(len(JOINTS))), ("mid-range", mid)):
        data.qpos[qadr] = pose
        mujoco.mj_forward(model, data)
        if hits := self_collisions(model, data):
            errors.append(f"self-collision at the {label} pose: {', '.join(hits)}")
    targets = [("hold mid-range", mid)]
    for k, name in enumerate(JOINTS):
        for frac in (0.1, 0.9):
            target = mid.copy()
            target[k] = lo[k] + frac * (hi[k] - lo[k])
            targets.append((f"{name} to {frac:.0%} of range", target))
    for label, target in targets:
        err = simulate(model, data, acts, qadr, mid, target)
        if err is None:
            errors.append(f"{label}: simulation became unstable")
        elif np.abs(err).max() > TRACKING_TOL:
            worst = int(np.abs(err).argmax())
            errors.append(f"{label}: {JOINTS[worst]} is {err[worst]:+.3f} rad off target")
    return errors


def check(path, rng):
    try:
        model = mujoco.MjModel.from_xml_path(str(path))
        scene = path.parent / "scene.xml"
        if scene.exists():
            mujoco.MjModel.from_xml_path(str(scene))
    except Exception as exc:
        return [f"does not compile: {exc}"]
    if errors := check_actuators(model):
        return errors
    urdf = path.with_suffix(".urdf")
    if urdf.exists():
        errors += check_urdf(model, urdf, rng)
    return errors + check_dynamics(model)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("models", nargs="*", type=Path, help="MJCF files (default: all follower models)")
    args = parser.parse_args()
    paths = args.models or [SIMULATION_DIR / p for p in DEFAULT_MODELS]
    failed = False
    for path in paths:
        errors = check(path, np.random.default_rng(0))
        print(f"{'FAIL' if errors else 'ok  '} {path}")
        for error in errors:
            print(f"     - {error}")
        failed |= bool(errors)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
