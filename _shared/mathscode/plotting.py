"""Channel-wide colours and axis helpers for Maths & Code figures.

Apply the style with use_style(), which uses LaTeX for text only when it is installed.
"""

import shutil

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import AutoMinorLocator


def use_style():
    """Apply the channel figure style.

    Text is rendered with LaTeX when a LaTeX installation is found, and with
    matplotlib's built-in maths renderer otherwise, so the notebooks run anywhere.
    """
    plt.style.use("mathscode.maths-and-code")
    if shutil.which("latex") is None:
        plt.rcParams["text.usetex"] = False


COLORS = {
    "exact": "#222222",        # reference / exact solution: near-black
    "neural": "#257de0",       # neural-network solution: blue
    "shade": "#f2f2f2",        # background shading (e.g. outside the training domain)
    "annotation": "#666666",   # grey text labels on the plot
    "minor_grid": "#efefef",   # minor gridlines (rcParams has only one grid colour)
}

MARKER = {"marker": "o", "mfc": "white", "mew": 2.5, "ms": 11}  # open-circle markers


def style_axes(ax, y_minor=2):
    """Add y minor ticks and draw the minor grid lighter than the major grid."""
    ax.yaxis.set_minor_locator(AutoMinorLocator(y_minor))
    ax.grid(which="minor", color=COLORS["minor_grid"], linewidth=0.6)


def shade_region(ax, x_start, x_end, label=None):
    """Shade a vertical band and write a label at its top centre."""
    ax.axvspan(x_start, x_end, color=COLORS["shade"], zorder=0)
    if label:
        ax.text((x_start + x_end) / 2, ax.get_ylim()[1], label,
                ha="center", va="top", color=COLORS["annotation"])


# --- 3D surfaces --------------------------------------------------------------

# Sequential blue for surfaces: light sky to deep blue, matching the slides' blue (#0284c7).
# Stops short of near-black so black mesh lines stay visible on the darkest parts.
SURFACE_CMAP = LinearSegmentedColormap.from_list(
    "mathscode_blues", ["#e0f2fe", "#7dd3fc", "#0284c7", "#075985"])


# Diverging red-white-blue for signed errors, white at zero.
ERROR_CMAP = LinearSegmentedColormap.from_list(
    "mathscode_error", ["#b91c1c", "#fca5a5", "#f8fafc", "#7dd3fc", "#0369a1"])


def _draw_surface(ax, x, y, z, mesh_stride, cmap, vmin, vmax, zlim, title, zlabel, view, zoom, zticks=None):
    """One 3D surface with black mesh lines, in the channel style."""
    ax.plot_surface(x, y, z, rstride=1, cstride=1, cmap=cmap, vmin=vmin, vmax=vmax,
                    linewidth=0, antialiased=False, shade=False)                 # smooth surface
    ax.plot_wireframe(x, y, z, rstride=mesh_stride, cstride=mesh_stride,
                      color="black", linewidth=0.5)                                 # mesh lines
    ax.set(xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], zlim=zlim)
    if zticks is not None:
        ax.set_zticks(zticks)
    ax.tick_params(axis="z", pad=18)          # space between the z ticks and their numbers
    ax.set_xlabel(r"$x$", labelpad=22)
    ax.set_ylabel(r"$y$", labelpad=22)
    ax.set_zlabel(zlabel, labelpad=30)
    ax.minorticks_off()
    ax.set_title(title, y=0.98)
    ax.view_init(*view)
    ax.set_box_aspect(None, zoom=zoom)
    ax.grid(False)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.fill = False
        axis.pane.set_edgecolor("none")


def plot_surfaces(x, y, surfaces, mesh_stride, error=None, view=(25, -55), zlim=None, zoom=1.0,
                  zlabel=r"$\Phi$"):
    """3D surfaces side by side on one shared colour scale, optionally followed by an error panel.

    x, y        : 2D grids (as from np.meshgrid)
    surfaces    : {panel title: 2D array of z values on the x, y grid}, e.g. exact and neural network
    mesh_stride : draw a black mesh line every mesh_stride grid samples (e.g. through the training points)
    error       : optional 2D array (e.g. neural minus exact), drawn last on its own symmetric scale
                  with a diverging colour map, in units of a power of ten given in the panel title
    view        : (elevation, azimuth) in degrees
    zlim        : optional (bottom, top) of the z axis of the surfaces; sets 5 evenly spaced z ticks
    zoom        : > 1 makes the surface fill more of its panel (3D axes leave empty space)
    Returns the figure.
    """
    vmin = min(z.min() for z in surfaces.values())
    vmax = max(z.max() for z in surfaces.values())
    n_panels = len(surfaces) + (error is not None)

    fig = plt.figure(figsize=(8 * n_panels, 7), constrained_layout=True)
    for i, (title, z) in enumerate(surfaces.items()):
        ax = fig.add_subplot(1, n_panels, i + 1, projection="3d")
        _draw_surface(ax, x, y, z, mesh_stride, SURFACE_CMAP, vmin, vmax, zlim or (vmin, vmax),
                      title, zlabel, view, zoom, zticks=np.linspace(*zlim, 5) if zlim else None)

    if error is not None:
        # Plot the error in units of 10^exponent so the z ticks are short numbers like -2, 0, 2
        exponent = int(np.floor(np.log10(np.abs(error).max())))
        scaled = error / 10.0**exponent
        limit = np.ceil(np.abs(scaled).max())   # whole number, so the z ticks are round
        ax = fig.add_subplot(1, n_panels, n_panels, projection="3d")
        _draw_surface(ax, x, y, scaled, mesh_stride, ERROR_CMAP, -limit, limit, (-limit, limit),
                      rf"error $\Phi_t - \Phi$ ($\times 10^{{{exponent}}}$)", r"$\Delta\Phi$", view, zoom,
                      zticks=np.linspace(-limit, limit, 5))
    return fig
