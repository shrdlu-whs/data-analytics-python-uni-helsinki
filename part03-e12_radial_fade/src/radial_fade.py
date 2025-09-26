#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np

def center(image):
    h, w = image.shape[:2]
    center_y = (h - 1) / 2
    center_x = (w - 1) / 2
    return (center_y, center_x)

def radial_distance(w, h):
    center_y, center_x = (h - 1) / 2, (w - 1) / 2
    y_indices, x_indices = np.indices((h, w))
    return np.sqrt((x_indices - center_x)**2 + (y_indices - center_y)**2)

def scale(a, tmin=0.0, tmax=1.0):
    amin = np.min(a)
    amax = np.max(a)
    if amin == amax:
        return np.full_like(a, tmin)  # constant array edge case
    scaled = (a - amin) / (amax - amin)
    return scaled * (tmax - tmin) + tmin

def radial_mask(image):
    h, w = image.shape[:2]
    distances = radial_distance(w, h)
    mask = 1.0 - scale(distances)
    return mask

def radial_fade(image):
    mask = radial_mask(image)
    if image.ndim == 3:
        return image * mask[:, :, np.newaxis]
    else:
        return image * mask


def main():
        # Load image
    image = mpimg.imread('src/painting.png')

    # Generate mask and faded image
    mask = radial_mask(image)
    faded = radial_fade(image)

    # Plot results
    fig, axes = plt.subplots(3, 1, figsize=(6, 12))

    axes[0].imshow(image)
    axes[0].set_title('Original Image')

    axes[1].imshow(mask, cmap='gray')
    axes[1].set_title('Radial Mask')

    axes[2].imshow(faded)
    axes[2].set_title('Radial Faded Image')

    for ax in axes:
        ax.axis('off')

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
