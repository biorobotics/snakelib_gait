from fractions import Fraction

from matplotlib import artist, patches, text
from matplotlib import pyplot as plt
from matplotlib.transforms import IdentityTransform
from mpl_toolkits.mplot3d import axes3d  # noqa: F401
import numpy as np


class ItemProperties:
    def __init__(self, fontsize=14, labelcolor='black', bgcolor='yellow',
                 alpha=1.0):
        self.fontsize = fontsize
        self.labelcolor = labelcolor
        self.bgcolor = bgcolor
        self.alpha = alpha


class MenuItem(artist.Artist):
    padx = 5
    pady = 5
    props = ItemProperties(labelcolor='black', bgcolor='yellow',
                           fontsize=7, alpha=0.2)

    def __init__(self, fig, labelstr, value):
        super().__init__()
        self.labelstr = labelstr
        self.label = text.Text(
            0, 0, self.labelstr,
            transform=IdentityTransform(),
            size=self.props.fontsize,
            color=self.props.labelcolor
        )
        self.fig = fig
        self.label.set_figure(self.fig)
        self.text_bbox = self.label.get_window_extent(
            self.fig.canvas.get_renderer())

        self.rect = patches.Rectangle((0, 0), 1, 1,
                                      alpha=self.props.alpha,
                                      facecolor=self.props.bgcolor)  # Will be updated later.

        # State variables for parameter changes
        self.value = value
        self.tempValue = value
        self.click_x = None
        self.isInt = isinstance(value, int)
        self.dragging = None
        self.update_value()

    def setup_events(self):
        self.release_event = self.fig.canvas.mpl_connect(
            'button_release_event',
            self.check_select
        )
        self.pressed_event = self.fig.canvas.mpl_connect(
            'button_press_event',
            self.check_pressed
        )

    def remove(self):
        # 1. Disconnect the canvas click listener
        if self.figure is not None and self.release_event is not None:
            self.figure.canvas.mpl_disconnect(self.pressed_event)
            if self.dragging:
                self.figure.canvas.mpl_disconnect(self.dragging)
            self.pressed_event = None
            self.dragging = None

        super().remove()

    def check_select(self, event):
        if not self.dragging:
            return
        self.value = self.tempValue
        self.figure.canvas.mpl_disconnect(self.dragging)

    def check_pressed(self, event):
        over, _ = self.rect.contains(event)
        if not over:
            return
        self.click_x = event.x
        self.dragging = self.figure.canvas.mpl_connect(
            'motion_notify_event',
            self.on_move
        )

    def update_value(self):
        self.label.set_text(f'{self.labelstr} = {self.tempValue}')

    def on_move(self, event):
        diff = (event.x - self.click_x) / 50.0
        if self.isInt:
            diff = int(diff)
        self.tempValue = self.value + diff
        self.update_value()

    def set_extent(self, x, y, w, h, depth):
        self.rect.set(x=x, y=y, width=w, height=h)
        self.label.set(position=(x + self.padx, y + depth + self.pady/2))
        self.hover = False

    def draw(self, renderer):
        self.rect.draw(renderer)
        self.label.draw(renderer)


class Menu:
    def __init__(self, fig, menuitems, x0, y0):
        self.figure = fig
        self.x0 = x0
        self.y0 = y0
        self.yLast = y0
        self.menuitems = {}
        self.set_items(menuitems)

        fig.canvas.mpl_connect('motion_notify_event', self.on_move)

    def __getitem__(self, key):
        return self.menuitems.__getitem__(key).tempValue

    def set_items(self, itemdict):
        for item in self.menuitems.values():
            item.remove()
        self.menuitems.clear()
        for key, value in itemdict.items():
            self.menuitems[key] = MenuItem(
                self.figure,
                key,
                value
            )

        self.yLast = self.y0

        if not self.menuitems:
            self.figure.canvas.draw_idle()
            return

        maxw = max(self.menuitems[key].text_bbox.width for key in itemdict)
        maxh = max(self.menuitems[key].text_bbox.height for key in itemdict)
        depth = max(-self.menuitems[key].text_bbox.y0 for key in itemdict)

        width = maxw + 2 * MenuItem.padx
        height = maxh + MenuItem.pady

        for item in self.menuitems.values():
            left = self.x0
            bottom = self.yLast - maxh - MenuItem.pady

            item.set_extent(left, bottom, width, height, depth)

            self.figure.add_artist(item)
            self.yLast -= maxh + MenuItem.pady

            item.setup_events()

        # self.figure.canvas.draw_idle()

    def on_move(self, event):
        # return
        self.figure.canvas.draw_idle()
        # self.figure.canvas.flush_events()


class SnakeVisualizer:
    def __init__(self, n_modules, module_length, name='', extra_functions=None):
        self.n_modules = n_modules
        self.module_length = module_length
        self.fig = plt.figure(figsize=(12, 6), layout='constrained')
        gs = self.fig.add_gridspec(1, 3, width_ratios=[1, 4, 2])
        # Set up menu
        self.axMenu = self.fig.add_subplot(gs[0, 0])
        self.axMenu.set_axis_off()
        self.menu = Menu(self.fig, {}, 10, 470)
        # Set up snake visualization
        self.axSnake = self.fig.add_subplot(gs[0, 1], projection='3d')
        self.axSnake.set_xlabel('X')
        self.axSnake.set_ylabel('Y')
        self.axSnake.set_zlabel('Z')
        self.joint_ts = None  # Set during self.update
        self.joint_angles = np.zeros((n_modules,))
        self.last_joint_angles = np.ones((n_modules,))
        label = f'{name} backbone' if name else 'Backbone'
        self.backbone, = self.axSnake.plot([], [], [], label=label)
        self.joints = self.axSnake.scatter([], [], [], label='')
        self.func = {}
        if extra_functions is not None:
            for f in extra_functions:
                self.func[f], = self.axSnake.plot([], [], [], label=f'{f}')
        self.axSnake.legend()
        # Set up joint angle graphs
        self.axGraph = self.fig.add_subplot(gs[0, 2])
        self.evenGraph, = self.axGraph.plot([], [], label='even')
        self.oddGraph, = self.axGraph.plot([], [], label='odd')
        self.axGraph.set_ylim(-2 * np.pi, 2 * np.pi)
        self.axGraph.legend()
        steps = np.linspace(-2, 2, 9)
        y_labels = [f'{Fraction(x).limit_denominator()} $\\pi$' for x in steps]
        self.axGraph.set_yticks(steps * np.pi, labels=y_labels)
        self.update()
        self.fig.canvas.draw()

    def update(self):
        # try:
        #     if np.all(self.last_joint_angles == self.joint_angles):
        #         return
        # except ValueError:
        #     pass
        self.last_joint_angles = self.joint_angles[:]
        new_n_modules = len(self.joint_angles)
        assert new_n_modules % self.n_modules == 0
        ratio = new_n_modules // self.n_modules
        ts = [np.eye(4)]
        spiral = np.array([pow(-1, int(i / 2)) for i in range(new_n_modules)])
        angles_spiraled = spiral * self.joint_angles
        # the "twisting" rotation from vectors in frame i to i+1
        R_x = np.array([
            [1, 0,  0, 0],
            [0, 0, -1, 0],
            [0, 1,  0, 0],
            [0, 0,  0, 1]])
        for a in angles_spiraled:
            R_z = np.mat([
                [np.cos(a), -np.sin(a), 0, 0],
                [np.sin(a),  np.cos(a), 0, 0],
                [0,          0,         1, 0],
                [0,          0,         0, 1]
            ])
            T = R_x @ R_z
            T[0:3, 3] = np.array([self.module_length / ratio, 0, 0]).reshape((3, 1))
            ts.append(ts[-1] @ T)
        self.joint_ts = np.asarray(ts)
        points = self.joint_ts[:, 0:3, 3]
        # Update X and Y data in 3D
        self.backbone.set_data(points[:, 0], points[:, 1])
        self.backbone.set_3d_properties(points[:, 2])
        self.joints._offsets3d = (points[:, 0], points[:, 1], points[:, 2])
        # Update X and Y data in 2D. Notice that we modify the values to match
        # the magnitude if we had self.n_modules number of joints
        self.axGraph.set_xticks(range(self.n_modules))
        self.axGraph.set_xlim(0, self.n_modules)
        self.evenGraph.set_data(
            np.arange(0, new_n_modules, 2) / ratio,
            self.joint_angles[0::2] * ratio
        )
        self.oddGraph.set_data(
            np.arange(1, new_n_modules, 2) / ratio,
            self.joint_angles[1::2] * ratio
        )

        # Compute min and max along each axis to get the span
        min_bounds = np.min(points, axis=0)
        max_bounds = np.max(points, axis=0)

        # Dimensions are sorted from largest spread to smallest (Length >= Width >= Height)
        dimensions = max_bounds - min_bounds
        center = (max_bounds + min_bounds) / 2
        max_dim = np.max(dimensions)
        self.axSnake.auto_scale_xyz(
            [center[0] - max_dim / 2, center[0] + max_dim / 2],
            [center[1] - max_dim / 2, center[1] + max_dim / 2],
            [center[2] - max_dim / 2, center[2] + max_dim / 2],
        )
        self.axSnake.relim()

    def set_func(self, name, points):
        self.func[name].set_data(points[:, 0], points[:, 1])
        self.func[name].set_3d_properties(points[:, 2])

    def draw(self):
        self.axSnake.redraw_in_frame()
        self.axGraph.redraw_in_frame()
        self.axMenu.redraw_in_frame()
