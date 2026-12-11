
# environment.py
# Member 2: 2D Environment and Visualization

import matplotlib.pyplot as plt

BASE_POSITION = (10, 10)


# Read object attributes safely
def _get(obj, names, default=None):

    for name in names:

        if hasattr(obj, name):
            return getattr(obj, name)

    return default


def _uav_id(uav):

    return _get(uav, ["uav_id", "id", "name"], "UAV")


def _uav_position(uav):

    return _get(uav, ["position", "pos"], BASE_POSITION)


def _package_id(package):

    return _get(package, ["package_id", "id"], "?")


def _package_destination(package):

    return _get(package, ["destination", "dest"], (0, 0))


# Calculate suitable graph limits
def _axis_limits(points, margin=10):

    xs = [p[0] for p in points]
    ys = [p[1] for p in points]

    x_min = min(xs) - margin
    x_max = max(xs) + margin

    y_min = min(ys) - margin
    y_max = max(ys) + margin

    if min(xs) >= 0:
        x_min = max(x_min, 0)

    if min(ys) >= 0:
        y_min = max(y_min, 0)

    return (x_min, x_max), (y_min, y_max)


# Main environment visualization function
def plot_environment(
    uav,
    packages,
    route=None,
    base=BASE_POSITION,
    show=True
):

    fig, ax = plt.subplots(figsize=(9, 7))

    # Collect all coordinates
    all_points = [base, _uav_position(uav)]

    all_points += [
        _package_destination(p)
        for p in packages
    ]

    if route:
        all_points += list(route)

    # Draw delivery route
    if route and len(route) >= 2:

        # Outbound route
        ax.plot(
            [p[0] for p in route[:2]],
            [p[1] for p in route[:2]],
            color="orange",
            linewidth=2.5,
            label="Outbound Route"
        )

        # Return route
        if len(route) >= 3:

            ax.plot(
                [p[0] for p in route[1:]],
                [p[1] for p in route[1:]],
                color="purple",
                linestyle="--",
                linewidth=2,
                label="Return Route"
            )

    # Draw package destinations
    for i, package in enumerate(packages):

        x, y = _package_destination(package)

        ax.scatter(
            x, y,
            color="red",
            marker="o",
            s=110,
            edgecolors="black",
            label="Package Destination" if i == 0 else None
        )

        ax.annotate(
            _package_id(package),
            (x, y),
            xytext=(8, 8),
            textcoords="offset points"
        )

    # Draw base
    ax.scatter(
        base[0], base[1],
        color="green",
        marker="s",
        s=180,
        edgecolors="black",
        label="Base"
    )

    ax.annotate(
        "Base",
        base,
        xytext=(-10, -18),
        textcoords="offset points",
        fontweight="bold"
    )

    # Draw UAV
    ux, uy = _uav_position(uav)

    ax.scatter(
        ux, uy,
        color="blue",
        marker="^",
        s=140,
        edgecolors="black",
        label=_uav_id(uav)
    )

    ax.annotate(
        _uav_id(uav),
        (ux, uy),
        xytext=(10, 10),
        textcoords="offset points",
        fontweight="bold"
    )

    # Format graph
    (x_min, x_max), (y_min, y_max) = _axis_limits(all_points)

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)

    ax.set_xlabel("X Coordinate (map units)")
    ax.set_ylabel("Y Coordinate (map units)")

    ax.set_title("UAV Delivery Environment")

    ax.grid(True, linestyle=":", alpha=0.7)

    ax.legend(loc="upper right")

    ax.set_aspect("equal", adjustable="box")

    plt.tight_layout()

    if show:
        plt.show()

    return fig, ax
