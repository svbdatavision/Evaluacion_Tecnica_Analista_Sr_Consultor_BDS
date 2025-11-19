#!/usr/bin/python
# -*- coding: utf-8 -*-

import math
from collections import namedtuple
import random

Point = namedtuple("Point", ['x', 'y'])

def distance(p1, p2):
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def solve_it(input_data):
    random.seed(123)
    
    # parse the input
    lines = input_data.split('\n')
    nodeCount = int(lines[0])
    points = []

    for i in range(1, nodeCount+1):
        x, y = lines[i].split()
        points.append(Point(float(x), float(y)))

    # ---------------------------
    #  Heurística: Nearest Neighbor
    # ---------------------------
    unvisited = set(range(1, nodeCount))  # excepto 0
    solution = [0]   # siempre empezamos en 0
    current = 0

    while unvisited:
        next_city = min(unvisited, key=lambda c: distance(points[current], points[c]))
        unvisited.remove(next_city)
        solution.append(next_city)
        current = next_city

    return solution


if __name__ == '__main__':
    file_location = "./tsp_70_1"
    with open(file_location, 'r') as input_data_file:
        input_data = input_data_file.read()
    print(solve_it(input_data))
