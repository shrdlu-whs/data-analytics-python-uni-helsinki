#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

def to_grayscale(image):
    grayscale_image = image
    print(image[10,10])
    rgb_weights = [0.2126, 0.7152, 0.0722]
    grayscale_image = grayscale_image[:,:] @ rgb_weights
    print(grayscale_image[10,10])
    return grayscale_image

def to_red(image):
    rgb_weights = [1, 0, 0]
    return image[:,:] * rgb_weights

def to_green(image):
    rgb_weights = [0, 1, 0]
    return image[:,:] * rgb_weights

def to_blue(image):
    rgb_weights = [0, 0, 1]
    return image[:,:] * rgb_weights

def main():
    painting = plt.imread("src/painting.png")
    print(painting.shape)
    print(f"The image consists of {painting.shape[0] * painting.shape[1]} pixels")
    plt.imshow(painting)
    plt.show()

    grayscale_image = to_grayscale(painting)
    
    plt.imshow(grayscale_image)
    plt.gray()
    plt.show()

    fig, ax = plt.subplots(3, 1)
    ax.shape
    ax[0].imshow(to_red(painting))
    ax[1].imshow(to_green(painting))
    ax[2].imshow(to_blue(painting))
    plt.show()

    

if __name__ == "__main__":
    main()
