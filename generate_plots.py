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
