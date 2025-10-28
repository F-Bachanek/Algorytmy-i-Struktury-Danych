import numpy as np
import matplotlib.pyplot as plt

def det(p1, p2, p3):
    return  (p2[1] - p1[1]) * (p3[0] - p2[0]) - (p3[1] - p2[1]) * (p2[0] - p1[0])

def convex_hull_1st(array):
    index = array.index(min(array))
    
    p = start = array[index]
    q = array[index + 1]
    visited = []

    while True:
        visited.append(p)
        for r in array:
            if (d := det(p, q, r)) > 0:
                q = r
        p, q = q, p
        if p == start:
            break

    return visited

def convex_hull_2nd(array):
    index = array.index(min(array))
    
    p = start = array[index]
    q = array[index + 1]
    visited = []

    while True:
        visited.append(p)
        for r in array:
            if (d := det(p, q, r)) < 0:
                continue
            if d > 0:
                q = r
            elif min(p, r) < q < max(p, r):
                q = r
        p, q = q, p
        if p == start:
            break

    return visited

def main():
    array = [(2, 2), (4, 3), (5, 4), (0, 3), (0, 2), (0, 0), (2, 1), (2, 0), (4, 0)]
        
    res = convex_hull_1st(array)
    print(res)

    plt.figure()
    for (x, y) in array:
        plt.scatter(x, y, c='red', s=100) 
    for (x,y) in res:
        plt.scatter(x, y, c='blue', s=50)
    plt.show()

    res = convex_hull_2nd(array)
    print(res)

    plt.figure()
    for (x, y) in array:
        plt.scatter(x, y, c='red', s=100) 
    for (x,y) in res:
        plt.scatter(x, y, c='blue', s=50)
    plt.show()

if __name__ == '__main__':
    main()