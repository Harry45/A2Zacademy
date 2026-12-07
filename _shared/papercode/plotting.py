"""Channel-wide colours and axis helpers for Paper & Code figures.

Use with the style sheet:  plt.style.use("papercode.paper-and-code")
"""

from matplotlib.ticker import AutoMinorLocator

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
