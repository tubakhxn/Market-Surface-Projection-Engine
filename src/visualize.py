def plot_all_in_one(surface, *args, **kwargs):
    """
    Display only the three 3D projections stacked vertically in a single window.
    """
    X, Y = np.meshgrid(np.linspace(-25, 25, surface.shape[0]), np.linspace(-25, 25, surface.shape[1]))
    Z = surface.values.T
    fig = plt.figure(figsize=(7, 14))
    # Ortho
    ax1 = fig.add_subplot(311, projection="3d")
    plot_surface(X, Y, Z, projection_type="ortho", ax=ax1, title="'ortho'\nfocal_length = ∞")
    # Persp (1)
    ax2 = fig.add_subplot(312, projection="3d")
    plot_surface(X, Y, Z, projection_type="persp", focal_length=1, ax=ax2, title="'persp'\nfocal_length = 1 (default)")
    # Persp (0.2)
    ax3 = fig.add_subplot(313, projection="3d")
    plot_surface(X, Y, Z, projection_type="persp", focal_length=0.2, ax=ax3, title="'persp'\nfocal_length = 0.2")
    plt.tight_layout()
    plt.show()
"""
visualize.py
3D surface and performance visualizations.
"""
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

def plot_surface(X, Y, Z, projection_type="persp", focal_length=1, ax=None, title=""):
    """
    Plot 3D surface with specified projection.
    """
    if ax is None:
        fig = plt.figure(figsize=(6, 4))
        ax = fig.add_subplot(111, projection="3d")
    # Use wireframe for mesh look
    ax.plot_wireframe(X, Y, Z, color="#1f77b4", linewidth=1)
    # Add contour on bottom for extra clarity
    ax.contour(X, Y, Z, zdir='z', offset=Z.min()-0.1, cmap="Blues", linewidths=0.5, alpha=0.7)
    ax.set_xlabel("")
    ax.set_ylabel("")
    ax.set_zlabel("")
    ax.set_xticks([-25, 0, 25])
    ax.set_yticks([-25, 0, 25])
    ax.set_zticks([-50, 0, 50])
    ax.set_title(title, fontsize=10, pad=10)
    ax.grid(True, linestyle=":", linewidth=0.5)
    # Projection settings
    if projection_type == "ortho":
        ax.dist = 7  # Simulate orthographic by increasing distance
        ax.get_proj = lambda: np.dot(Axes3D.get_proj(ax), np.diag([1, 1, 1, 1]))
    elif projection_type == "persp":
        ax.dist = 7
        ax.get_proj = lambda: np.dot(Axes3D.get_proj(ax), np.diag([focal_length, focal_length, 1, 1]))
    return ax

def plot_all_projections(surface):
    """
    Plot 3 subplots: ortho, persp (1), persp (0.2)
    """
    # For demo, use a meshgrid from -25 to 25 to match the example image
    X, Y = np.meshgrid(np.linspace(-25, 25, surface.shape[0]), np.linspace(-25, 25, surface.shape[1]))
    Z = surface.values.T
    fig = plt.figure(figsize=(12, 4))
    # Ortho
    ax1 = fig.add_subplot(131, projection="3d")
    plot_surface(X, Y, Z, projection_type="ortho", ax=ax1, title="'ortho'\nfocal_length = ∞")
    # Persp (1)
    ax2 = fig.add_subplot(132, projection="3d")
    plot_surface(X, Y, Z, projection_type="persp", focal_length=1, ax=ax2, title="'persp'\nfocal_length = 1 (default)")
    # Persp (0.2)
    ax3 = fig.add_subplot(133, projection="3d")
    plot_surface(X, Y, Z, projection_type="persp", focal_length=0.2, ax=ax3, title="'persp'\nfocal_length = 0.2")
    plt.subplots_adjust(wspace=0.3)
    plt.show()

def plot_equity_curve(strat_equity, bh_equity):
    plt.figure(figsize=(10, 4))
    plt.plot(strat_equity, label="Strategy")
    plt.plot(bh_equity, label="Buy & Hold", linestyle="--")
    plt.title("Equity Curve")
    plt.xlabel("Date")
    plt.ylabel("Cumulative Return")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_signal_heatmap(signals):
    plt.figure(figsize=(10, 5))
    plt.imshow(signals.T, aspect="auto", cmap="bwr", interpolation="nearest")
    plt.colorbar(label="Signal")
    plt.title("Signal Heatmap (Assets x Time)")
    plt.xlabel("Time Index")
    plt.ylabel("Asset Index")
    plt.tight_layout()
    plt.show()
