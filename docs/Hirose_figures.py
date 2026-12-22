from matplotlib import patches as mpatches
from matplotlib import path as mpath
from matplotlib import pyplot as plt
import numpy as np
from scipy.special import fresnel, jv

plt.rcParams.update({
    'mathtext.fontset': 'cm',
    'font.family': 'STIXGeneral'
})

# plt.style.use('dark_background')
# plt.style.use('https://github.com/dhaitz/matplotlib-stylesheets/raw/master/pitayasmoothie-dark.mplstyle')


def fig_3_1():
    _, axs = plt.subplots(3, 2)
    for i, ax in enumerate(axs.flatten()):
        # Set up axes and limits
        ax.axis('off')
        ax.set_xlim(0, 6.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_aspect('equal')
        xmin, xmax = ax.get_xlim()
        ymin, ymax = ax.get_ylim()
        # Draw x axis
        props = {
            'arrowstyle': '-|>',
            'color': plt.rcParams['text.color'],
            'lw': 1,
            'mutation_scale': 10
        }
        ax.annotate('', xy=(xmax, 0), xytext=(xmin, 0), arrowprops=props)
        # Draw y axis
        props['arrowstyle'] = '<|-|>'
        ax.annotate('', xy=(0, ymax), xytext=(0, ymin), arrowprops=props)
        if i % 2:
            # Labels for right column
            ax.text(6.5, -.1, '$s$', ha='right', va='top')
            ax.text(-.2, 0, r'$\mathrm{O}$', ha='right', va='center')
            ax.text(1, -.1, r'$\mathrm{P}$', ha='center', va='top')
            if i == 1:
                ax.text(2, -.1, r'$\mathrm{O}$', ha='center', va='top')
                ax.text(3, .1, r'$\mathrm{P}$', ha='center', va='bottom')
            else:
                ax.text(2, 0, r'$\mathrm{O}$', ha='left', va='bottom')
                ax.text(3, -.1, r'$\mathrm{P}$', ha='center', va='top')
        else:
            # Labels for left column
            ax.text(6.5, -.1, '$x$', ha='right', va='top')
            ax.text(-.2, 1.5, '$y$', ha='right', va='top')
            ax.text(-.2, 0, r'$\mathrm{O}$', ha='right', va='center')
            ax.text(1, 1.2, r'$\mathrm{P}$', ha='center', va='center')
            ax.text(2.1, 0, r'$\mathrm{O}$', ha='left', va='bottom')
            ax.text(3, -1.1, r'$\mathrm{P}$', ha='center', va='top')

    axs[0, 0].plot(
        [0, 1, 2, 3, 4, 5, 6],
        [0, 1, 0, -1, 0, 1, 0],
        color=plt.rcParams['text.color'],
    )

    axs[0, 1].plot(
        [0, 0.95, 0.95, 1.05, 1.05, 2.95, 2.95, 3.05, 3.05, 4.95, 4.95, 5.05, 5.05, 6],
        [0, 0, 1, 1, 0, 0, -1, -1, 0, 0, 1, 1, 0, 0],
        color=plt.rcParams['text.color'],
    )

    angle = 15
    diameter = 2 / (np.cos(np.deg2rad(angle)))
    offset = np.sin(np.deg2rad(angle)) * diameter / 2
    axs[1, 0].add_patch(mpatches.Arc(
        (1, -offset), diameter, diameter,
        angle=0, theta1=angle, theta2=180 - angle, lw=1.5, color=plt.rcParams['text.color']
    ))
    axs[1, 0].add_patch(mpatches.Arc(
        (3, offset), diameter, diameter,
        angle=0, theta1=180 + angle, theta2=360 - angle, lw=1.5, color=plt.rcParams['text.color']
    ))
    axs[1, 0].add_patch(mpatches.Arc(
        (5, -offset), diameter, diameter,
        angle=0, theta1=angle, theta2=180 - angle, lw=1.5, color=plt.rcParams['text.color']
    ))

    axs[1, 1].plot(
        [0, 0, 2, 2, 4, 4, 6, 6],
        [0, 0.6, 0.6, -0.6, -0.6, 0.6, 0.6, 0],
        color=plt.rcParams['text.color']
    )

    xs = np.linspace(0, np.pi * 3, 200)
    axs[2, 0].plot(
        np.linspace(0, 6, 200), np.sin(xs), color=plt.rcParams['text.color'], lw=1.5
    )
    axs[2, 1].plot(
        np.linspace(0, 6, 200), np.sin(xs) / (1+np.cos(xs)**2) ** (3/2),
        color=plt.rcParams['text.color']
    )

    axs[2, 0].text(
        3, -2, r'(a) Curve of body shape',
        fontsize=11, ha='center', va='center'
    )
    axs[2, 1].text(
        3, -2, r'(a) Muscle contraction along $s$ axis',
        fontsize=11, ha='center', va='center'
    )

    axs[0, 0].text(-2, 0, r'(1)', fontsize=11, ha='center', va='center')
    axs[1, 0].text(-2, 0, r'(2)', fontsize=11, ha='center', va='center')
    axs[2, 0].text(-2, 0, r'(3)', fontsize=11, ha='center', va='center')

    plt.figtext(
        0.5, -0.05,
        'Figure 3.1: Relation of gliding body-shape curve (a) to curvature along the body axis (b)',  # noqa: E501
        ha='center', fontsize=12, wrap=True
    )


def fig_3_2():
    max_s = np.pi * 3
    ds = max_s / 1000
    s = np.arange(0, max_s, ds)

    _, axs = plt.subplots(2, 1)
    for ax in axs:
        # Set up axes and limits
        ax.axis('off')
        ax.set_xlim(0, 3 * np.pi + 0.5)
        ax.set_ylim(-1.25, 1.25)
        ax.set_aspect(1.7)
        xmin, xmax = ax.get_xlim()
        ymin, ymax = ax.get_ylim()
        # Draw x axis
        props = {
            'arrowstyle': '-|>',
            'color': plt.rcParams['text.color'],
            'lw': 1.5,
            'mutation_scale': 15
        }
        ax.annotate('', xy=(xmax, 0), xytext=(xmin, 0), arrowprops=props)
        ax.text(
            xmax-0.4, -0.2,
            r'$s$ (Distance along body axis)',
            fontsize=11,
            ha='left',
            va='top'
        )
        # Draw y axis
        props['arrowstyle'] = '<|-|>'
        ax.annotate('', xy=(0, ymax), xytext=(0, ymin), arrowprops=props)
        ax.text(
            0.3, ymax,
            r'Curvature',
            fontsize=11,
            ha='center',
            va='bottom'
        )

    # Umetami's clothoid formulation
    def rho_s_clothoid(x, _):
        phase = (x + np.pi / 2)
        direction = 1 if phase % (np.pi * 2) < np.pi else -1
        return (direction * phase % (np.pi * 2)) / (np.pi / 2) - 1

    drho_ds_clothoid = np.diff(
        [rho_s_clothoid(x, None) for x in s],
        prepend=1
    ) / ([ds] * len(s))

    axs[0].plot(
        s, drho_ds_clothoid,
        linestyle='--', color=plt.rcParams['text.color'], label=r'$\frac{d\rho}{ds}$'
    )
    axs[0].plot(
        s, [rho_s_clothoid(x, None) for x in s],
        linestyle='-', color=plt.rcParams['text.color'], label=r'$\rho(s)$'
    )
    axs[0].legend(bbox_to_anchor=(1.02, 1), loc='upper left', framealpha=1.0)
    axs[0].text(
        -4, 0,
        '(a) Clothoid curve\n      (composite curve of\n       a clothoid spiral)',
        fontsize=11, ha='left', va='center', multialignment='left')

    def drho_ds_serpenoid(x, y):
        return np.cos(x)

    def rho_s_serpenoid(x, y):
        return np.sin(x)

    axs[1].plot(
        s, drho_ds_serpenoid(s, None),
        linestyle='--', color=plt.rcParams['text.color'], label=r'$\frac{d\rho}{ds}$'
    )
    axs[1].plot(
        s, rho_s_serpenoid(s, None),
        linestyle='-', color=plt.rcParams['text.color'], label=r'$\rho(s)$'
    )
    axs[1].legend(bbox_to_anchor=(1.02, 1), loc='upper left', framealpha=1.0)
    axs[1].text(
        -4, 0,
        r'(b) Serpenoid curve', fontsize=11, ha='left', va='center'
    )
    plt.figtext(
        0.5, 0.02,
        'Figure 3.2: Curvature distribution $\\rho(s)$ of two curves approximating body shape, and distribution of its first derivative $d\\rho(s) /ds$.',   # noqa: E501
        ha='center', fontsize=12, wrap=True
    )


def fig_3_3():
    # Set up plot and axes
    _, ax = plt.subplots()
    ax.spines[['left', 'bottom']].set_position(('data', 0))
    ax.spines[['top', 'right']].set_visible(False)
    ax.set_xticks(np.concat([np.arange(-1, -.1, 0.1), np.arange(0.1, 1, 0.1)]))
    ax.set_yticks(np.concat([np.arange(-1, 0, 0.1), np.arange(0.1, 1, 0.1)]))
    ax.tick_params(axis='both', labelsize=8)

    # Generate curve length
    L = 5.5
    s = np.linspace(-L, L, 1000)

    # scipy.special.fresnel returns (S, C) where S is sine integral, C is cosine integral
    S, C = fresnel(s)

    ax.plot(C, S, color=plt.rcParams['text.color'])

    # Calculate the exact points for the ticks (every 0.1 seconds)
    t_ticks = np.concat([np.arange(0, L/2, 0.1), np.arange(-L/2, 0, 0.1)])
    y_ticks, x_ticks = fresnel(t_ticks)

    # Compute the perpendicular (normal) angle at each tick mark
    tangent_angle = (np.pi / 2) * (t_ticks ** 2)
    normal_angle = tangent_angle + (np.pi / 2)

    # Calculate normal vector components for the tick marks
    tick_length = 0.03
    dx = tick_length * np.cos(normal_angle)
    dy = tick_length * np.sin(normal_angle)

    ax.quiver(
        x_ticks, y_ticks, dx, dy,
        scale_units='xy', scale=1, headlength=0, headaxislength=0,
        width=0.003, color=plt.rcParams['text.color'],
    )

    # Label axes
    ax.text(
        0.5, -0.2,
        r'$C(s)$',
        fontsize=12, ha='center', va='center',
        backgroundcolor=plt.rcParams['axes.facecolor']
    )
    ax.text(
        -0.2, 0.5,
        r'$S(s)$',
        fontsize=12, ha='right', va='center', rotation=90,
        backgroundcolor=plt.rcParams['axes.facecolor']
    )
    plt.figtext(
        0.5, 0.02,
        'Figure 3.3: Clothoid spiral.',
        ha='center', fontsize=12, wrap=True
    )


def eq_3_5(s, l, alpha):  # noqa: E741
    """Calculate alpha_s.

    Args:
        s: Partial arc length along curve where 0 <= s <= l
        l: Total arc length of curve (usually 1.0)
        alpha: Winding angle in radians

    Returns:
        alpha_s: Angle at arc length s
    """
    return (1 - (s / l) ** 2) * alpha


def eq_3_8(s, l, alpha):  # noqa: E741
    """Umetani and Hirose's clothoid curve formulation.

    Args:
        s: Position on curve s where 0 <= s <= l
        l: Total length of curve (usually 1.0)
        alpha: Winding angle in radians

    Returns:
        2xN numpy array [x(s), y(s)] where N is length of s
    """
    S, C = fresnel(1 / l * np.sqrt(2 * alpha / np.pi) * s)
    size_normalization = l * np.sqrt(np.pi / (2 * alpha))
    rotation = np.array([
            [np.cos(alpha), -np.sin(alpha)],
            [np.sin(alpha),  np.cos(alpha)]
    ])
    xy_mat = np.array([
            [1.0,  0.0],
            [0.0, -1.0]
    ])
    return size_normalization * rotation @ xy_mat @ np.array([C, S])


def add_angle_label(ax, origin, angle_deg, label='', angle_0=0.0, radius=0.05, lines=False):
    angle_rad = np.deg2rad(angle_deg)
    angle_0_rad = np.deg2rad(angle_0)
    arc = mpatches.Arc(xy=origin, width=radius*2, height=radius*2, angle=0,
                       theta1=angle_0,
                       theta2=angle_0 + angle_deg,
                       color=plt.rcParams['text.color'], lw=1, ls='-')
    ax.add_patch(arc)
    if label:
        ax.text(
            radius * 1.2 * np.cos(angle_rad / 2 + angle_0_rad) + origin[0],
            radius * 1.2 * np.sin(angle_rad / 2 + angle_0_rad) + origin[1],
            label, color=plt.rcParams['text.color'], fontsize=11,
            ha='left', va='center'
        )

    if lines:
        line_length = radius * 1.3
        end = (
                line_length * np.cos(angle_0_rad) + origin[0],
                line_length * np.sin(angle_0_rad) + origin[1]
        )
        line_a = mpatches.FancyArrowPatch(
                posA=origin,
                posB=end,
                arrowstyle='-',
                color=plt.rcParams['text.color'],
        )
        end = (
                line_length * np.cos(angle_rad + angle_0_rad) + origin[0],
                line_length * np.sin(angle_rad + angle_0_rad) + origin[1]
        )
        line_b = mpatches.FancyArrowPatch(
                posA=origin,
                posB=end,
                arrowstyle='-',
                color=plt.rcParams['text.color'],
        )
        ax.add_patch(line_a)
        ax.add_patch(line_b)


def fig_3_4():
    _, ax = plt.subplots()
    ax.axis('off')
    ax.set_xlim(0, 0.8)
    ax.set_ylim(0, 0.7)
    xmin, xmax = ax.get_xlim()
    ymin, ymax = ax.get_ylim()
    ax.set_xlim(-.1, 0.8)
    # X-axis
    arrowprops = {
        'arrowstyle': '-|>',
        'color': plt.rcParams['text.color'],
        'lw': 1.5,
        'mutation_scale': 15
    }
    ax.annotate('', xy=(xmax, 0), xytext=(xmin, 0), arrowprops=arrowprops)
    # Y-axis
    ax.annotate('', xy=(0, ymax), xytext=(0, ymin), arrowprops=arrowprops)

    l = 1.0  # noqa: E741
    s = np.linspace(0, l, 1000)
    alpha_deg = 60
    alpha = np.deg2rad(alpha_deg)

    # Add curve
    x_s, y_s = eq_3_8(s, l, alpha)
    ax.plot(x_s, y_s, color=plt.rcParams['text.color'], linewidth=2)
    ax.set_aspect('equal')

    # Add alpha label
    add_angle_label(ax, (0, 0), alpha_deg, r'$\alpha ~ \text{\(winding angle\)}$')

    # Add Q and alpha_s labels
    sample_idx = 600
    sample_point = (x_s[sample_idx], y_s[sample_idx])
    sample_angle = np.rad2deg(eq_3_5(s[sample_idx], l, alpha))
    ax.add_patch(mpatches.Circle(sample_point, radius=0.01, color=plt.rcParams['text.color']))
    ax.text(sample_point[0], sample_point[1] + 0.01,
            r'$\mathbf{Q}$', ha='center', va='bottom')
    ax.text(0, -0.01,
            r'$\mathbf{O}$', ha='center', va='top')
    add_angle_label(ax, sample_point, sample_angle, r'$\alpha_s$',
                    radius=0.15, lines=True)

    # Add dashed rectangle and P label
    end_point = (x_s[-1], y_s[-1])
    ax.add_patch(mpatches.Rectangle(
        (0, 0),
        end_point[0],
        end_point[1],
        fill=False,
        color=plt.rcParams['text.color'],
        ls='--',
    ))
    ax.text(end_point[0], end_point[1] + 0.01,
            r'$\mathbf{P}(s=1)$', ha='center', va='bottom')
    ax.text(- 0.01, end_point[1],
            r'$y\,(l)$', ha='right', va='center')
    ax.text(end_point[0], - 0.01,
            r'$x\,(l)$', ha='center', va='top')

    # Add s label
    offsets = np.vstack([
        -np.sin(eq_3_5(s[:sample_idx], l, alpha)),
        np.cos(eq_3_5(s[:sample_idx], l, alpha)),
    ]).T * 0.05
    verts = np.vstack([x_s[:sample_idx], y_s[:sample_idx]]).T + offsets
    codes = [mpath.Path.MOVETO] + [mpath.Path.LINETO] * (len(verts) - 2) + [mpath.Path.STOP]
    path = mpath.Path(verts, codes)
    ax.add_patch(mpatches.FancyArrowPatch(
            path=path, arrowstyle='<|-|>',
            mutation_scale=10, color=plt.rcParams['text.color'], connectionstyle='bar',
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
            posA=[0, 0],
            posB=offsets[0] * 1.5,
            arrowstyle='-', color=plt.rcParams['text.color']
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
            posA=sample_point,
            posB=sample_point + offsets[-1] * 1.5,
            arrowstyle='-', color=plt.rcParams['text.color']
    ))
    ax.text(
            x_s[sample_idx//2] + offsets[sample_idx//2, 0] * 2,
            y_s[sample_idx//2] + offsets[sample_idx//2, 1] * 2,
            r'$s$', fontsize=14
    )

    plt.figtext(
        0.5, 0.02, r'Figure 3.4: Nomenclature of each section of gliding form, interval $\mathbf{[O,P]}$.',  # noqa: E501
        ha='center', fontsize=12, wrap=True
    )


def fig_3_5():
    _, ax = plt.subplots()
    ax.axis('off')
    ax.set_xlim(0, 0.8)
    ax.set_ylim(0, 0.7)
    ax.set_xlim(-.1, 0.8)
    points = [np.array([0, -0.1])]
    alpha = np.deg2rad(90)
    theta_s = np.deg2rad(30)
    delta_s = 0.28
    for i in range(4):
        dx = np.cos(alpha) * delta_s
        dy = np.sin(alpha) * delta_s
        points.append(points[-1] + [dx, dy])
        alpha -= theta_s
    points[-1] -= [0.1, 0]
    points = np.array(points)
    dx = np.cos(np.deg2rad(-30)) * 0.04
    dy = np.sin(np.deg2rad(-30)) * 0.04
    ax.add_patch(mpatches.FancyArrowPatch(
            posA=points[1] + [dx, dy],
            posB=points[2] + [dx, dy],
            arrowstyle='<|-|>', color=plt.rcParams['text.color'],
            mutation_scale=15
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
            posA=points[1],
            posB=points[1] + [dx * 1.2, dy * 1.2],
            arrowstyle='-', color=plt.rcParams['text.color'],
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
            posA=points[2],
            posB=points[2] + [dx * 1.2, dy * 1.2],
            arrowstyle='-', color=plt.rcParams['text.color'],
    ))

    delta_s_pos = (points[1] + points[2]) / 2 + [dx * 1.5, dy * 1.5]

    ax.text(
        delta_s_pos[0], delta_s_pos[1],
        r'$\delta s$ (length of line element)',
        fontsize=12
    )
    ax.text(
        points[1, 0] - 0.02, points[1, 1],
        r'$O$',
        ha='right',
        va='center',
        fontsize=12,
    )
    ax.text(
        points[2, 0] - 0.02, points[2, 1],
        r'$Q$',
        ha='right',
        va='center',
        fontsize=12,
    )

    add_angle_label(ax, points[2], 30, r'$\theta (s)$ (bending angle)',
                    angle_0=30, radius=delta_s * 0.8, lines=True)

    ax.scatter(points[:-1, 0], points[:-1, 1], color=plt.rcParams['text.color'])

    ax.plot(points[:, 0], points[:, 1], color=plt.rcParams['text.color'])

    plt.figtext(
        0.5, 0.02, r'Figure 3.5: Nomenclature of unit curve sections.',
        ha='center', fontsize=12, wrap=True)


def fig_3_6():
    _, ax = plt.subplots()
    xs = np.linspace(-np.pi * 3/2, np.pi * 2.8)
    ys = (2 + xs*0.05) * np.sin(xs)
    headmin = ys[np.argmin(ys[0:len(xs) // 4])]
    ys[xs < -np.pi/2] = (ys[xs < -np.pi/2] - headmin) * 0.4 + headmin

    verts = np.vstack([xs, ys]).T
    codes = [mpath.Path.MOVETO] + [mpath.Path.LINETO] * (len(verts) - 2) + [mpath.Path.STOP]
    path = mpath.Path(verts, codes)
    ax.add_patch(mpatches.FancyArrowPatch(
            path=path, arrowstyle='<|-',
            mutation_scale=20, color=plt.rcParams['text.color'], connectionstyle='bar',
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
            (0, -0.5), (np.pi/2, -0.5), arrowstyle='<|-|>',
            mutation_scale=7, color=plt.rcParams['text.color'], lw=0.5,
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
            (0, 0), (0, -0.7), arrowstyle='-',
            mutation_scale=7, color=plt.rcParams['text.color'], lw=0.5,
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
            (np.pi/2, 2.15), (np.pi/2, -0.7), arrowstyle='-',
            mutation_scale=7, color=plt.rcParams['text.color'], lw=0.5,
    ))
    ax.text(np.pi/4, -1, '$x~(l)$', ha='center')
    ax.text(0, 0.1, r'$\mathrm{O}$', ha='right')
    ax.text(np.pi/2, 2.2, r'$\mathrm{P}$', ha='center')
    ax.axis('off')

    add_angle_label(ax, (0, 0), 60, r'$\alpha$', radius=.5)

    ax.set_aspect('equal')
    ax.plot(xs, (2 + xs*0.05), lw=0.5, color=plt.rcParams['text.color'])
    ax.plot(xs, np.zeros_like(xs), lw=0.5, color=plt.rcParams['text.color'])
    ax.plot(xs, -(2 + xs*0.05), lw=0.5, color=plt.rcParams['text.color'])

    plt.figtext(
        0.5, 0.2, r'Figure 3.6: Procedure for determining centreline and winding angle $\alpha$ of gliding curve',  # noqa: E501
        ha='center', fontsize=12, wrap=True
    )


def eq_3_17(s, l, alpha, epsilon=1e-16):  # noqa: E741
    s = np.asarray(s)
    sum_x = np.zeros_like(s, dtype=float)
    sum_y = np.zeros_like(s, dtype=float)
    m = 1
    while True:
        dx = (-1)**m     / (2 * m)     * jv(2 * m,     alpha) * np.sin(m               * np.pi * (s / l))  # noqa: E303, E221, E501
        dy = (-1)**(m-1) / (2 * m - 1) * jv(2 * m - 1, alpha) * np.sin((2 * m - 1) / 2 * np.pi * (s / l))  # noqa: E303, E221, E501
        sum_x += dx
        sum_y += dy
        if np.all(np.abs(dx) < epsilon) and np.all(np.abs(dy) < epsilon):
            break
        if m > 50:
            raise RuntimeError(f'Infinite sum hit m > 100 before epsilon < {epsilon}')
        m += 1

    x_s = s * jv(0, alpha) + (4*l / np.pi) * sum_x
    y_s =                    (4*l / np.pi) * sum_y  # noqa: E222

    return x_s, y_s


def fig_3_7():
    _, ax = plt.subplots()
    alpha_deg = 56
    alpha = np.deg2rad(alpha_deg)
    # As an example, calculate a serpenoid curve
    s = np.linspace(0, 1.0, 1000)
    x1s, y1s = eq_3_17(s, 1.0, alpha)
    x1s, y1s = np.multiply(1 / x1s[-1], [x1s, y1s])
    # Calculate corresponding sinusoid
    y2s = np.tan(alpha) / (np.pi / 2) * np.sin(x1s * (np.pi / 2))
    ax.plot(x1s, y1s, label='Measured curve\nof gliding snake', color=plt.rcParams['text.color'])
    ax.plot(x1s, y2s, ls='--', label='Postulated curve', color=plt.rcParams['text.color'])
    ax.set_aspect('equal')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(
        0.8, 0.8, r'$\Delta A$', fontsize=14
    )
    ax.text(
        0.66, 0.3, r'$A$', fontsize=14
    )
    ax.text(
        1, -0.05, r'$x~(l)$', fontsize=12, ha='center'
    )
    ax.text(
        1.1, 0.3, r'$\Psi \equiv \frac{\Delta A}{A}$', fontsize=12
    )
    # Remove ticks and labels
    ax.set_xticks([])
    ax.set_yticks([])
    ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
    # Shade the area between serpenoid and sinusoid
    plt.fill_between(
        x1s, y1s, y2s, color='orange', alpha=0.2, label='Shaded Area'
    )
    plt.fill_between(
        x1s, y1s, np.zeros_like(y1s), color='lightblue', alpha=0.2, label='Shaded Area'
    )
    add_angle_label(ax, (0, 0), alpha_deg, r'$\alpha$', radius=.1)

    plt.figtext(
        0.5, 0, r'Figure 3.7: Definition of estimate $\Psi$ of degree of similarity of curve shapes',  # noqa: E501
        ha='center', fontsize=12, wrap=True
    )


def fig_serpenoid_vs_clothoid(ax, l, alpha_deg, loc='lower right'):  # noqa: E741
    alpha = np.deg2rad(alpha_deg)
    s = np.linspace(0, l, 1000)
    x_s = s
    y_s = np.tan(alpha) / (np.pi / 2) * np.sin(s * (np.pi / 2))
    ax.plot(x_s, y_s, label='sinusoid')
    x_s, y_s = eq_3_17(s, l, alpha)
    x_s, y_s = np.multiply(1 / x_s[-1], [x_s, y_s])
    ax.plot(x_s, y_s, label='serpenoid')
    x_s, y_s = eq_3_8(s, l, alpha)
    x_s, y_s = np.multiply(1 / x_s[-1], [x_s, y_s])
    ax.plot(x_s, y_s, label='clothoid', ls='--')
    x_s = s
    radius = 1 / np.sin(alpha)
    y_s = -np.cos(alpha) * radius + np.sqrt(radius ** 2 - (x_s - 1)**2)
    ax.plot(x_s, y_s, label='arc')

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.5)

    ax.set_xticks([0, 0.5, 1])
    ax.set_yticks([0, 0.5, 1, 1.5])

    add_angle_label(ax, (0, 0), alpha_deg, f'$\\alpha = {alpha_deg}^\\circ$',
                    radius=0.1)
    ax.legend(loc=loc, fontsize=10)
    ax.set_aspect('equal')


def fig_3_8():
    _, axs = plt.subplots(nrows=1, ncols=3, figsize=(12, 4))
    fig_serpenoid_vs_clothoid(axs[0], 1, 56, loc='upper left')
    fig_serpenoid_vs_clothoid(axs[1], 1, 64)
    fig_serpenoid_vs_clothoid(axs[2], 1, 75)

    plt.figtext(
        0.5, 0, r'Figure 3.8: Comparison of approximation curves and observed curves',
        ha='center', fontsize=12, wrap=True
    )


if __name__ == '__main__':
    fig_3_1()
    plt.savefig('Hirose_3_1.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
    fig_3_2()
    plt.savefig('Hirose_3_2.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
    fig_3_3()
    plt.savefig('Hirose_3_3.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
    fig_3_4()
    plt.savefig('Hirose_3_4.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
    fig_3_5()
    plt.savefig('Hirose_3_5.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
    fig_3_6()
    plt.savefig('Hirose_3_6.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
    fig_3_7()
    plt.savefig('Hirose_3_7.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
    fig_3_8()
    plt.savefig('Hirose_3_8.svg', format='svg', dpi=300, bbox_inches='tight')
    plt.show()
