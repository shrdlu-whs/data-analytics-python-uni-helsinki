#!/usr/bin/env python3

import numpy as np
import scipy.linalg

def unit_vector(vector):
    """ Returns the unit vector of the vector.  """
    return vector / np.linalg.norm(vector)

def vector_angles(X, Y):
    if X.shape != Y.shape:
        raise ValueError("Input vectors must have the same shape")
    inner = np.sum(X * Y, axis=1)
    x_u = np.linalg.norm(X, axis=1)
    y_u = np.linalg.norm(Y, axis=1)
    cos = inner / (x_u * y_u)
    angles = np.arccos(np.clip(cos, -1, 1))
    
    return np.degrees(angles)


def main():
    a = np.random.randn(2, 3)
    b = np.random.randn(2, 3)
    print(vector_angles(a, b))

if __name__ == "__main__":
    main()
