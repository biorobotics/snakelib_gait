import numpy as np
from scipy.linalg import expm

from .shape import Shape


def serpenoid(
        phase, n, offset, amplitude,
        spatial_frequency, time_frequency, phase_shift):
    """Generate a single-backbone sinusoidal curve.

    Args:
        phase:
            Abstract time value that lets us set where we are in the gait cycle
        n:
            Abstract spatial position along the backbone. For a typical gait it
            might be [0, 2, 4, ..] or [1, 3, 5, ...]. This and the parameters
            that follow can be a single float or an array of shape (N,).
        offset:
            The offset about which the sine wave is centered.
        amplitude:
            Amplitude of the sin wave.
        spatial_frequency:
            Inverse of wavelength or 1 / (the number of modules in one cycle).
            By using frequency instead of wavelenth, waves which are purely
            temporal in nature can be represented with a frequency of zero
            rather than an infinit wavelength.
        time_frequency:
            How many cycles this wave goes through with respect to phase.
        phase_shift:
            Offset between the two backbone curves in phase

    Returns:
        Output joint angles
    """
    return offset + amplitude * np.sin(
        np.pi * 2 * (spatial_frequency * n + time_frequency * phase + phase_shift))


def compound_serpenoid(
        phase, n_modules, offsets, amplitudes,
        spatial_frequencies, time_frequencies,
        phase_shift):
    """Generate a dual-backbone sinusoidal curve.

    Args:
        phase:
            Abstract time value that lets us set where we are in the gait cycle.
        n_modules:
            Integer representing number of modules or a list of positions along
            the backbone. For a typical gait it might be [0, 1, 2, 3, ..].
        offsets:
            The offsets about which each sine wave is centered. This can be a an
            array of shape (2,) or (n_modules, 2).
        amplitudes:
            Amplitudes of each sin wave. This can be a an array of shape (2,)
            or (n_modules, 2).
        spatial_frequencies:
            Inverse of wavelengths or 1 / (the number of modules in one cycle).
            By using frequency instead of wavelenth, waves which are purely
            temporal in nature can be represented with a frequency of zero
            rather than an infinite wavelength. This is an array of shape (2,).
        time_frequencies:
            How many cycles each wave goes through with respect to phase. This
            is an array of shape (2,).
        phase_shift:
            Phase offset added to the second backbone curve.

    Returns:
        Shape object representing the joint angles
    """
    if isinstance(n_modules, int):
        n = np.arange(n_modules, dtype=float)
    else:
        n = np.asarray(n_modules)
    backbones = []
    for i in range(2):
        backbones.append(serpenoid(
            phase,
            n,
            offsets[i],
            amplitudes[i],
            spatial_frequencies[i],
            time_frequencies[i],
            phase_shift if i else 0
        ))
    return Shape.from_angles(backbones[0], backbones[1])


# https://ieeexplore.ieee.org/document/1642140
def get_bellows_twist(ka, kb):
    """Calculate the instantaneous twist based on the bellows model.

    Args:
        ka: Array of shape (N,) representing the lateral curvature
        kb: Array of shape (N,) representing the dorsal curvature

    Returns:
        Array of shape (N, 4, 4) representing the zero-torsion body twist along
        the backbone of the robot.
    """
    N = len(ka)
    xi = np.zeros((N, 4, 4), dtype=np.float64)
    xi[:, 0, 1] = kb
    xi[:, 0, 2] = -ka
    xi[:, 0, 3] = 1.0
    xi[:, 1, 0] = -kb
    xi[:, 1, 2] = 0
    xi[:, 2, 0] = ka
    xi[:, 2, 1] = 0
    return xi


def continuous_serpenoid(
        n_points, phase, n_modules, module_length, offset, amplitude,
        spatial_frequency, time_frequency, phase_shift, T0):
    """Generate a compound serpenoid curve as if with infinitely many modules.

    Args:
        n_points:
            How many points to generate along the smooth backbone curve. Low
            numbers could result in an incorrect curvature.
        phase:
            Abstract time value that lets us set where we are in the gait cycle.
        n_modules:
            Integer representing number of modules. The arc-length of the
            output curve will be n_modules * module_length
        module_length:
            Float representing the length of one module. This is in the same
            unit as the output positions.
        offsets:
            The offsets about which each sine wave is centered. This can be a an
            array of shape (2,) or (n_modules, 2).
        amplitudes:
            Amplitudes of each sin wave. This can be a an array of shape (2,)
            or (n_modules, 2).
        spatial_frequencies:
            Inverse of wavelengths or 1 / (the number of modules in one cycle).
            By using frequency instead of wavelenth, waves which are purely
            temporal in nature can be represented with a frequency of zero
            rather than an infinite wavelength. This is an array of shape (2,).
        time_frequencies:
            How many cycles each wave goes through with respect to phase. This
            is an array of shape (2,).
        phase_shift:
            Phase offset added to the second backbone curve.

    Returns:
        Array of shape (n_points, 4, 4) representing the continuous module
        frame along the backbone of the snake.
    """
    s_grid = np.linspace(0, n_modules * module_length, n_points)
    h = np.diff(s_grid)
    s_mid = s_grid[:-1] + 0.5 * h

    # Evaluate curvatures at all grid points and midpoints
    ka_nodes = serpenoid(
        phase, s_grid / module_length, offset, amplitude,
        spatial_frequency, time_frequency, 0
    ) / module_length / 2
    kb_nodes = serpenoid(
        phase, s_grid / module_length, offset, amplitude,
        spatial_frequency, time_frequency, phase_shift) / module_length / 2
    ka_mid = serpenoid(
        phase, s_mid / module_length, offset, amplitude,
        spatial_frequency, time_frequency, 0
    ) / module_length / 2
    kb_mid = serpenoid(
        phase, s_mid / module_length, offset, amplitude,
        spatial_frequency, time_frequency, phase_shift
    ) / module_length / 2

    # Construct stage twists 1-4
    xi_nodes = get_bellows_twist(ka_nodes, kb_nodes)
    k1 = xi_nodes[:-1]
    k2 = get_bellows_twist(ka_mid, kb_mid)
    # k3 is equal to k2
    k4 = xi_nodes[1:]

    # 4th-order Munthe-Kaas step
    h_b = h[:, None, None]
    lie_bracket = k1 @ k4 - k4 @ k1
    simpsons_rule = (k1 + 4.0 * k2 + k4) / 6.0  # Quadratic approximation
    omega = h_b * simpsons_rule + (h_b**2 / 12.0) * lie_bracket

    # Compute all relative step transforms T_step[i] = expm(omega[i])
    T_steps = expm(omega)

    # Accumulate global transforms sequentially
    N = len(s_grid)
    T_hist = np.empty((N, 4, 4), dtype=np.float64)
    T_hist[0] = T0
    for i in range(N - 1):
        T_hist[i + 1] = T_hist[i] @ T_steps[i]

    return T_hist
