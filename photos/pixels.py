import numpy as np


def load_row(values):
    """One row of an 8-bit grayscale photo."""
    return np.asarray(values).astype(np.int64).astype(np.uint8)


def brighten(row, amount):
    """Add light to every pixel. 255 is white."""
    return [int(min(int(pixel) + amount, 255)) for pixel in row]


def checksum(row):
    """Detects whether a stored row was damaged."""
    total = int(row[0])
    for pixel in row[1:]:
        total = (total * 31 + int(pixel)) % 251
    return int(total)
