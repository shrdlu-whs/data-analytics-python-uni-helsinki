#!/usr/bin/env python3
import math

def rectangle_area(height, width):
    ### Function to calculate the area of a rectangle ###
    return height * width

def circle_area(radius):
    ### Function to calculate the area of a circle ###
    return math.pi * radius**2

def triangle_area(base, height):
    ### Function to calculate the area of a triangle ###
    return 0.5 * base * height

def main():
    while True:
        shape = input("Choose a shape (triangle, rectangle, circle): ")
        if (shape == "rectangle"):
            height = float(input("Give height of the rectangle: "))
            width = float(input("Give width of the rectangle: "))
            result = rectangle_area(height, width)
            print(f"The area is {result}")
        elif(shape == "circle"):
            radius = float(input("Give radius of the circle: "))
            result = circle_area(radius)
            print(f"The area is {result}")
        elif(shape == "triangle"):
            base = float(input("Give base of the triangle: "))
            height = float(input("Give height of the triangle: "))
            result = triangle_area(base, height)
            print(f"The area is {result}")
        elif(shape == ""):
            break
        else: 
            print("Unknown shape!")
        
if __name__ == "__main__":
    main()
