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
