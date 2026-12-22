import csv  # noqa: I001

from gaits import compound_serpenoid, continuous_serpenoid
from matplotlib import pyplot as plt
import numpy as np
from scipy.linalg import expm
from snake_visualizer import SnakeVisualizer


def helix_params_from_serpenoid(module_length, amplitude, spatial_frequency):
    """Return curvature and torsion of a helix based on serpenoid parameters."""
    tau = spatial_frequency * np.pi * 2 / module_length
    kappa = amplitude / module_length / 2
    return kappa, tau


def angle_between_lines(a0, a1, b0, b1):
    a = np.subtract(a1, a0)
    b = np.subtract(b1, b0)
    return np.arctan2(np.linalg.norm(np.cross(a, b)), np.dot(a, b))


def distance_between_lines(a0, a1, b0, b1, tol=1e-12):
    a0, a1, b0, b1 = (np.asarray(x, dtype=float) for x in (a0, a1, b0, b1))
    da = a1 - a0
    db = b1 - b0

    na = np.linalg.norm(da)
    nb = np.linalg.norm(db)
    if na < tol or nb < tol:
        raise ValueError('The two points on each line must be distinct.')

    ua = da / na
    ub = db / nb
    diff = b0 - a0
    cross = np.cross(ua, ub)
    cross_norm = np.linalg.norm(cross)

    if cross_norm < tol:
        return float(np.linalg.norm(np.cross(ua, diff)))
    return float(abs(np.dot(diff, cross)) / cross_norm)


def helix_from_serpenoid(
    phase,
    n_modules,
    module_length,
    amplitude,
    spatial_frequency,
    time_frequency,
    n_points=500,
    T=None,
):
    kappa, tau = helix_params_from_serpenoid(
        module_length,
        amplitude,
        spatial_frequency
    )
    s = np.linspace(0, n_modules * module_length, n_points)
    # Combined parameter omega
    w = np.sqrt(kappa**2 + tau**2)
    # Exact analytical solutions for X, Y, and Z positions
    x = (tau**2 / w**2) * s + (kappa**2 / w**3) * np.sin(w * s)
    y = (kappa / w**2) * (np.cos(w * s) - 1)
    z = (kappa * tau / w**2) * s - (kappa * tau / w**3) * np.sin(w * s)
    pts = np.vstack([x, y, z, np.ones_like(x)])
    phi = time_frequency * phase * np.pi * 2
    R_x = [[1,             0,              0, 0],
           [0,  np.cos(-phi),  -np.sin(-phi), 0],
           [0,  np.sin(-phi),   np.cos(-phi), 0],
           [0,             0,              0, 1]]
    if T is None:
        T = np.eye(4)
    pts = T @ R_x @ pts
    return pts[0:3].T


def helix_frame_from_serpenoid(
    phase,
    n_modules,
    module_length,
    amplitude,
    spatial_frequency,
    time_frequency,
    n_frames=500,
    T0=None,
):
    kappa, tau = helix_params_from_serpenoid(
        module_length,
        amplitude,
        spatial_frequency,
    )
    s = np.linspace(0, n_modules * module_length, n_frames)
    if not len(s):
        return np.eye(4).reshape((1, 4, 4))
    twist = np.array([
        [0,      kappa, 0,   1],
        [-kappa, 0,     tau, 0],
        [0,      -tau,  0,   0],
        [0,      0,     0,   0]
    ])
    phi = time_frequency * phase * np.pi * 2
    R_x = [[1,             0,              0, 0],
           [0,  np.cos(-phi),  -np.sin(-phi), 0],
           [0,  np.sin(-phi),   np.cos(-phi), 0],
           [0,             0,              0, 1]]
    if T0 is None:
        T0 = np.eye(4)
    return T0 @ R_x @ expm([v * twist for v in s])


if __name__ == '__main__':
    n_modules = 16
    module_length = 2 * np.pi / n_modules
    viz = SnakeVisualizer(n_modules, module_length, '', ['helix', 'center', 'frame_a', 'frame_b'])
    viz.menu.set_items({
        'phase': 0.0,
        'n_modules': 16,
        'subdivisions': 0,
        'amplitude': 2.0,
        'spatial_frequency': 0.8,
        'window_pos': 8,
    })
    log = [['spatial_frequency', 'amplitude', 'module_length', 'center_angle', 'center_distance']]

    def update_angles():
        viz.n_modules = viz.menu['n_modules']
        viz.module_length = np.pi * 2 / viz.menu['n_modules']
        phase = viz.menu['phase']
        # phase = time.process_time() / 3
        ratio = 2**viz.menu['subdivisions']
        # ratio = 1
        ratio_inv = 1 / ratio
        offset = 0.0
        amplitude = viz.menu['amplitude']
        spatial_frequency = viz.menu['spatial_frequency'] / viz.n_modules
        time_frequency = 5.0
        switch = max(0, min(viz.n_modules - 1, viz.menu['window_pos']))
        anglesA = compound_serpenoid(
            phase,
            viz.n_modules * ratio,
            [offset * ratio_inv] * 2,
            [amplitude * ratio_inv] * 2,
            [spatial_frequency * ratio_inv] * 2,
            [time_frequency] * 2,
            0.25
        )
        anglesB = compound_serpenoid(
            phase + 0.25,
            viz.n_modules * ratio,
            [offset * ratio_inv] * 2,
            [amplitude * ratio_inv] * 2,
            [spatial_frequency * ratio_inv] * 2,
            [time_frequency] * 2,
            0.25
        )
        mask = np.ones_like(anglesB)
        mask[switch * ratio:] = 0
        angles = anglesA * mask + anglesB * (1-mask)
        viz.joint_angles = angles
        viz.update()
        phase_offset = spatial_frequency * switch / time_frequency
        T_a = continuous_serpenoid(
            int(100 / (switch / viz.n_modules)),
            phase,
            switch,
            viz.module_length,
            0,
            amplitude,
            spatial_frequency,
            time_frequency,
            0.25,
            viz.joint_ts[0]
        )
        T_b = continuous_serpenoid(
            int(100 / ((viz.n_modules - switch) / viz.n_modules)),
            phase + phase_offset + 0.25,
            viz.n_modules - switch,
            viz.module_length,
            0,
            amplitude,
            spatial_frequency,
            time_frequency,
            0.25,
            T_a[-1]
        )
        T_c = helix_frame_from_serpenoid(
            phase,
            switch,
            viz.module_length,
            amplitude,
            spatial_frequency,
            time_frequency,
            n_frames=switch,
            T0=viz.joint_ts[0]
        )
        T_d = helix_frame_from_serpenoid(
            phase + phase_offset + 0.25,
            viz.n_modules-switch,
            viz.module_length,
            amplitude,
            spatial_frequency,
            time_frequency,
            n_frames=viz.n_modules-switch,
            T0=T_a[-1]
        )
        viz.set_func('helix', np.vstack([
            T_a[:, 0:3, 3],
            [[np.nan] * 3],
            T_b[:, 0:3, 3],
            [[np.nan] * 3],
            # T_c[:,0:3,3],
            # [[np.nan] * 3],
            # T_d[:,0:3,3],
        ]))
        kappa, tau = helix_params_from_serpenoid(
            viz.module_length,
            amplitude,
            spatial_frequency
        )
        radius_vec = np.array([0, -kappa / (kappa**2 + tau**2), 0, 1]).T
        p0 = (T_c[0] @ radius_vec).T[0:3]
        p1 = (T_c[-1] @ radius_vec).T[0:3]
        p2 = (T_d[0] @ radius_vec).T[0:3]
        p3 = (T_d[-1] @ radius_vec).T[0:3]
        try:
            center_angle = np.rad2deg(angle_between_lines(p0, p1, p2, p3))
            center_distance = distance_between_lines(p0, p1, p2, p3)
            log.append([
                spatial_frequency,
                amplitude,
                viz.module_length,
                center_angle,
                center_distance
            ])
        except ValueError:
            pass
        viz.set_func('center', np.vstack([
            p0, p1,
            [[np.nan] * 3],
            p2, p3,
        ]))
        p1 = (T_a[-1][:, 3]).T[0:3]
        p2 = (T_a[-1] @ np.array([0, 0.1, 0, 1]).T).T[0:3]
        p3 = (T_a[-1] @ np.array([0, 0, 0.1, 1]).T).T[0:3]
        viz.set_func('frame_a', np.vstack([
            [[np.nan] * 3],
            p1, p2,
            [[np.nan] * 3],
            p1, p3,
        ]))
        p1 = (viz.joint_ts[switch * ratio][:, 3]).T[0:3]
        p2 = (viz.joint_ts[switch * ratio] @ np.array([0, 0.1, 0, 1]).T).T[0:3]
        p3 = (viz.joint_ts[switch * ratio] @ np.array([0, 0, 0.1, 1]).T).T[0:3]
        viz.set_func('frame_b', np.vstack([
            [[np.nan] * 3],
            p1, p2,
            [[np.nan] * 3],
            p1, p3,
        ]))
        viz.draw()

    timer = viz.fig.canvas.new_timer(interval=12)
    timer.add_callback(update_angles)
    timer.start()

    plt.show()

    with open('log.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(log)
