import numpy as np
from functools import lru_cache
from time import perf_counter

@lru_cache(maxsize=None)
def recursive(P, T, i, j):
    if i == 0:
        return j
    elif j == 0:
        return i

    insert_cost = 1 + recursive(P, T, i, j - 1)
    del_cost = 1 + recursive(P, T, i - 1, j)
    swap_cost = recursive(P, T, i - 1, j - 1) + int(P[i] != T[j])

    return min(insert_cost, del_cost, swap_cost)

def PD(P, T):
    sizeT, sizeP = len(T), len(P)

    D = [[0 for j in range(sizeT)] for i in range(sizeP)]
    R = [['X' for j in range(sizeT)] for i in range(sizeP)]
    D[0] = [i for i in range(sizeT)]
    R[0] = ['I' for i in range(sizeT)]

    for j in range(sizeP):
        D[j][0] = j
        R[j][0] = 'D'
    R[0][0] = 'X'

    for i in range(1, sizeP):
        for j in range(1, sizeT):
            swap = ('M', D[i - 1][j - 1]) if P[i] == T[j] else ('S', D[i - 1][j - 1] + 1)
            ID, cost = min(swap, ('D', D[i - 1][j] + 1) ,('I', D[i][j - 1] + 1), key=lambda x: x[1])
            D[i][j] = cost
            R[i][j] = ID
    
    return D[-1][-1], R

def path(R):
    current = R[-1][-1]
    row, col = len(R) - 1, len(R[0]) - 1
    ID_list = []

    while current != 'X':
        if current == 'D':
            row -= 1
        elif current == 'I':
            col -= 1
        else:
            row -= 1
            col -= 1
        
        ID_list.append(current)
        current = R[row][col]

    return "".join(ID_list[::-1])

def substring_search(P, T):
    sizeT, sizeP = len(T), len(P)

    D = [[0 for j in range(sizeT)] for i in range(sizeP)]
    R = [['X' for j in range(sizeT)] for i in range(sizeP)]

    for j in range(sizeP):
        D[j][0] = j
        R[j][0] = 'D'
    R[0][0] = 'X'

    for i in range(1, sizeP):
        for j in range(1, sizeT):
            swap = ('M', D[i - 1][j - 1]) if P[i] == T[j] else ('S', D[i - 1][j - 1] + 1)
            ID, cost = min(swap, ('D', D[i - 1][j] + 1) ,('I', D[i][j - 1] + 1), key=lambda x: x[1])
            D[i][j] = cost
            R[i][j] = ID
    
    return D[-1].index(min(D[-1])) - (len(P) - 1)

def common_sequence(P, T):
    sizeT, sizeP = len(T), len(P)

    D = [[0 for j in range(sizeT)] for i in range(sizeP)]
    R = [['X' for j in range(sizeT)] for i in range(sizeP)]
    D[0] = [i for i in range(sizeT)]
    R[0] = ['I' for i in range(sizeT)]

    for j in range(sizeP):
        D[j][0] = j
        R[j][0] = 'D'
    R[0][0] = 'X'

    for i in range(1, sizeP):
        for j in range(1, sizeT):
            swap = ('M', D[i - 1][j - 1]) if P[i] == T[j] else ('S', D[i - 1][j - 1] + 1e5)
            ID, cost = min(swap, ('D', D[i - 1][j] + 1) ,('I', D[i][j - 1] + 1), key=lambda x: x[1])
            D[i][j] = cost
            R[i][j] = ID
    
    current = R[-1][-1]
    row, col = len(R) - 1, len(R[0]) - 1
    ID_list = []

    while current != 'X':
        if current == 'D':
            row -= 1
        elif current == 'I':
            col -= 1
        else:
            col -= 1
            ID_list.append(P[row])
            row -= 1

        current = R[row][col]

    return "".join(ID_list[::-1])

def main():
    P, T = ' kot', ' koń'
    print(recursive(P, T, 3, 3))

    P, T = ' biały autobus', ' czarny autokar'
    print(PD(P, T)[0])

    P, T = ' thou shalt not', ' you should not'
    print(path(PD(P, T)[1]))

    P, T = ' ban', ' mokeyssbanana'
    print(substring_search(P, T))

    P, T = ' republican', ' democrat'
    print(common_sequence(P, T))

    P, T = ' 243517698', ' 123456789'
    print(common_sequence(P, T))

if __name__ == '__main__':
    main()