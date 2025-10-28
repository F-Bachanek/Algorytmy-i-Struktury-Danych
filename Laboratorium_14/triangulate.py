import numpy as np
from time import perf_counter

def length(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    return np.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2) + np.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2) + np.sqrt((x1 - x3) ** 2 + (y1 - y3) ** 2)

def recursive(array, i, j):
    if (j - i + 1) < 3:
       return 0
    
    costs = []
    for k in range(i + 1, j):
        costs.append(recursive(array, i, k) + recursive(array, k, j) + length(array[i], array[k], array[j]))
    
    return min(costs)

def iterative(array):
    size = len(array)
    D = [[0 for _ in range(size)] for _ in range(size)]

    for step in range(2, size):
        for i in range(0, size - step):
            costs = [D[i][k] + D[k][i + step] + length(array[i], array[k], array[i + step]) for k in range(i + 1, i + step)]
            D[i][i + step] = min(costs)
           
    return D[0][-1]

def main():
    test1 = [[0, 0], [1, 0], [2, 1], [1, 2], [0, 2]]
    test2 = [[0, 0], [4, 0], [5, 4], [4, 5], [2, 5], [1, 4], [0, 3], [0, 2]]

    t_start = perf_counter()
    t = recursive(test1, 0, 4)
    t_stop = perf_counter()
    print(f"{t_stop-t_start:.7f}")
    print(f"{t:.3f}")
    
    t_start = perf_counter()
    t = recursive(test2, 0, 7)
    t_stop = perf_counter()
    print(f"{t_stop-t_start:.7f}")
    print(f"{t:.3f}")

    t_start = perf_counter()
    t = iterative(test1)
    t_stop = perf_counter()
    print(f"{t_stop-t_start:.7f}")
    print(f"{t:.3f}")
    
    t_start = perf_counter()
    t = iterative(test2)
    t_stop = perf_counter()
    print(f"{t_stop-t_start:.7f}")
    print(f"{t:.3f}")
    
if __name__ == "__main__":
    main()