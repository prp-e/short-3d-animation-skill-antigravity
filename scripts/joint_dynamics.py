"""Bake bounded angular motors in radians, independently of Blender playback rate."""
from math import exp, isfinite, sin, tau


def driven_joint(targets, fps, *, frequency, damping, limits, gravity=0.0,
                 parent=None, carry=0.0, substeps=8, pins=None):
    """Sample a pendulum with a pose motor. Parent angles and targets are per frame.

    Targets are local angles, parent samples are absolute angles on the same
    axis. Frequency is in Hz, damping is a ratio and carry scales the opposing
    impulse from a change in parent angular velocity. Pins use zero-based indices.
    Gravity is signed g / effective length. Each pin fixes an angle and resets
    angular velocity, for example when a foot reaches a planted pose.
    """
    if type(substeps) is not int:
        raise ValueError("Substeps must be an integer")
    if not all(map(isfinite, (fps, frequency, damping, gravity, carry, *limits))):
        raise ValueError("Motor settings must be finite")
    if fps <= 0 or substeps < 1 or frequency <= 0 or damping < 0:
        raise ValueError("Invalid motor settings")
    lo, hi = limits
    if lo >= hi or not len(targets):
        raise ValueError("Supply ordered limits and a pose track")
    if parent is not None and len(parent) != len(targets):
        raise ValueError("Parent and child need the same sample clock")
    pins = pins or {}
    if not all(map(isfinite, targets)) or (parent is not None and not all(map(isfinite, parent))):
        raise ValueError("Angle tracks must be finite")
    for index, value in pins.items():
        if type(index) is not int or not 0 <= index < len(targets) or not isfinite(value):
            raise ValueError("Supply finite pins within the track")
    dt = 1.0 / (fps * substeps)
    omega = tau * frequency
    if (omega**2 + abs(gravity)) * dt**2 >= 1:
        raise ValueError("Increase substeps for this frequency or gravity")
    drag = exp(-2 * damping * omega * dt)

    def clamp(v):
        return max(lo, min(hi, v))

    x, speed, last = clamp(pins.get(0, targets[0])), 0.0, 0.0
    values = [x]
    for i in range(1, len(targets)):
        base = 0 if parent is None else parent[i]
        rate = 0 if parent is None else (base - parent[i-1]) * fps
        impulse = carry * (last - rate)
        last = rate
        if i in pins:
            x, speed = clamp(pins[i]), 0.0
        else:
            for j in range(substeps):
                u = (j + 1) / substeps
                goal = targets[i-1] * (1-u) + targets[i] * u
                torque = omega**2 * (goal-x) - gravity * sin(x+base)
                speed = (speed + torque * dt + impulse / substeps) * drag
                proposed = x + speed * dt
                x = clamp(proposed)
                if proposed != x:
                    speed = 0.0
        values.append(x)
    return values
