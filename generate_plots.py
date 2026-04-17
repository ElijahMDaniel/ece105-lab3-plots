"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.axes import Axes


def generate_data(seed):
    """Generate synthetic temperature data for two sensors.

    Parameters
    ----------
    seed : int
        Seed for NumPy's random number generator to make results reproducible.

    Returns
    -------
    sensor_a : numpy.ndarray
        Sensor A temperatures in degrees Celsius, shape (200,), sampled from
        a normal distribution with mean 25 and standard deviation 3.
    sensor_b : numpy.ndarray
        Sensor B temperatures in degrees Celsius, shape (200,), sampled from
        a normal distribution with mean 27 and standard deviation 4.5.
    timestamps : numpy.ndarray
        Timestamp values in seconds, shape (200,), sampled uniformly from
        0 to 10.
    """
    rng = np.random.default_rng(seed)
    n_readings = 200

    sensor_a = rng.normal(loc=25.0, scale=3.0, size=n_readings)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=n_readings)
    timestamps = rng.uniform(low=0.0, high=10.0, size=n_readings)

    return sensor_a, sensor_b, timestamps

# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.
def plot_scatter(
    sensor_a: np.ndarray, sensor_b: np.ndarray, timestamps: np.ndarray, ax: Axes
) -> None:
    """Draw a scatter plot of both sensors versus time on a provided axes.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Sensor A temperature readings in degrees Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Sensor B temperature readings in degrees Celsius, shape (200,).
    timestamps : numpy.ndarray
        Timestamp values in seconds corresponding to each reading, shape (200,).
    ax : matplotlib.axes.Axes
        Existing Axes object to modify in place.

    Returns
    -------
    None
        This function modifies ``ax`` directly and does not return a value.
    """
    ax.scatter(timestamps, sensor_a, color="blue", alpha=0.7, s=28, label="Sensor A")
    ax.scatter(
        timestamps, sensor_b, color="orange", alpha=0.7, s=28, label="Sensor B"
    )
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Temperature (C)")
    ax.set_title("Sensor Temperature Readings over Time")
    ax.legend()
    return None


# Create plot_histograms(sensor_a, sensor_b, timestamps, ax) that draws
# the histogram from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.
def plot_histogram(
    sensor_a: np.ndarray, sensor_b: np.ndarray, timestamps: np.ndarray, ax: Axes
) -> None:
    """Draw overlaid sensor histograms on a provided axes.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Sensor A temperature readings in degrees Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Sensor B temperature readings in degrees Celsius, shape (200,).
    timestamps : numpy.ndarray
        Timestamp values in seconds, shape (200,). Included for API consistency
        with other plotting functions and not used in this histogram.
    ax : matplotlib.axes.Axes
        Existing Axes object to modify in place.

    Returns
    -------
    None
        This function modifies ``ax`` directly and does not return a value.
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, color="blue", label="Sensor A")
    ax.hist(sensor_b, bins=30, alpha=0.5, color="orange", label="Sensor B")

    mean_a = np.mean(sensor_a)
    mean_b = np.mean(sensor_b)
    ax.axvline(mean_a, color="blue", linestyle="--", linewidth=2, label="Sensor A mean")
    ax.axvline(
        mean_b, color="orange", linestyle="--", linewidth=2, label="Sensor B mean"
    )

    ax.set_xlabel("Temperature (C)")
    ax.set_ylabel("Count")
    ax.set_title("Temperature Distributions: Sensor A vs Sensor B")
    ax.legend()
    return None

# Create plot_boxplots(sensor_a, sensor_b, timestamps, ax) that draws
# the box plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.
def plot_boxplot(
    sensor_a: np.ndarray, sensor_b: np.ndarray, timestamps: np.ndarray, ax: Axes
) -> None:
    """Draw a side-by-side box plot of sensor temperatures on a provided axes.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Sensor A temperature readings in degrees Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Sensor B temperature readings in degrees Celsius, shape (200,).
    timestamps : numpy.ndarray
        Timestamp values in seconds, shape (200,). Included for API consistency
        with other plotting functions and not used in this box plot.
    ax : matplotlib.axes.Axes
        Existing Axes object to modify in place.

    Returns
    -------
    None
        This function modifies ``ax`` directly and does not return a value.
    """
    ax.boxplot([sensor_a, sensor_b])
    ax.set_xticks([1, 2], ["Sensor A", "Sensor B"])
    ax.set_ylabel("Temperature (deg C)")
    ax.set_title("Sensor Temperature Distributions (Box Plot)")

    overall_mean = np.mean(np.concatenate([sensor_a, sensor_b]))
    ax.axhline(
        overall_mean,
        color="gray",
        linestyle="--",
        linewidth=1.5,
        label="Overall mean",
    )
    ax.legend()
    return None

# Create main() that generates data, creates a 1x3 subplot figure,
# calls each plot function, adjusts layout, and saves as sensor_analysis.png
# at 150 DPI with tight bounding box.
def main() -> None:
    """Generate data, draw all three plots, and save a combined figure.

    Parameters
    ----------
    None
        This function takes no arguments.

    Returns
    -------
    None
        This function saves the figure to disk and returns nothing.
    """
    sensor_a, sensor_b, timestamps = generate_data(seed=7561)

    fig, axes = plt.subplots(2, 2, figsize=(18, 5))
    plot_scatter(sensor_a, sensor_b, timestamps, axes[0, 0])
    plot_histogram(sensor_a, sensor_b, timestamps, axes[0, 1])
    plot_boxplot(sensor_a, sensor_b, timestamps, axes[1, 0])

    fig.tight_layout()
    fig.savefig("sensor_analysis.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    return None


if __name__ == "__main__":
    main()
