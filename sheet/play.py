"""Paint q on the right, strike the material on the left."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.animation import FuncAnimation
from medium import Sheet


def playground():
    s = Sheet()
    y, x = np.indices(s.q.shape)
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 5))
    fig.subplots_adjust(left=.03, right=.97, top=.86, bottom=.14, wspace=.06)
    flame = a.imshow(s.flame, cmap='inferno', vmin=0, vmax=.45, interpolation='nearest')
    tuning = b.imshow(s.q, cmap='cividis', vmin=.22, vmax=.38, interpolation='nearest')
    for ax in (a, b):
        ax.set_axis_off()
    a.set_title('Flame · click to strike')
    b.set_title('Paint q · dark is fast, light is slow')
    fig.text(.5, .08, '1 fast (.22)     2 normal (.30)     3 slow (.38)     D slow disc     L / R strike edges',
             ha='center')
    fig.text(.5, .025, 'Space pauses     C clears activity     X also clears the paint', ha='center')
    brush, paused, elapsed = .38, False, 0
    status = fig.suptitle('')

    def mouse(event):
        if event.xdata is None or event.ydata is None:
            return
        dist2 = (x-event.xdata)**2 + (y-event.ydata)**2
        if event.inaxes is b and event.button == 1:
            s.q[dist2 <= 25] = brush
        elif event.inaxes is a and event.name == 'button_press_event':
            s.strike(dist2 <= 1)

    def key(event):
        nonlocal paused, brush, elapsed
        k = event.key
        if k in ('1', '2', '3'):
            brush = {'1': .22, '2': .30, '3': .38}[k]
        elif k in ('l', 'r'):
            s.strike(x == (4 if k == 'l' else 76))
        elif k == 'd':
            s.q[(x-40)**2 + (y-40)**2 <= 15**2] = .38
        elif k in ('c', 'x'):
            s.flame.fill(0)
            s.energy.fill(1)
            elapsed = 0
            if k == 'x':
                s.q.fill(.30)
        elif k == ' ':
            paused = not paused

    def advance(_):
        nonlocal elapsed
        if not paused:
            for _ in range(8):
                s.step()
                elapsed += s.dt
        flame.set_data(s.flame)
        tuning.set_data(s.q)
        status.set_text(f'Brush {brush:.2f}    ·    {elapsed:.2f} s' + ('    paused' if paused else ''))

    fig.canvas.mpl_connect('button_press_event', mouse)
    fig.canvas.mpl_connect('motion_notify_event', mouse)
    fig.canvas.mpl_connect('key_press_event', key)
    movie = FuncAnimation(fig, advance, interval=40, cache_frame_data=False)
    plt.show()
    return movie


if __name__ == '__main__':
    playground()
