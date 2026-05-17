import numpy as np


def generate_wave(
    amplitude: float,
    frequency: float,
    points: int,
) -> tuple[np.ndarray, np.ndarray]:

    x = np.linspace(0.0, 10.0, points)
    y = amplitude * np.sin(frequency * x)

    return x, y
