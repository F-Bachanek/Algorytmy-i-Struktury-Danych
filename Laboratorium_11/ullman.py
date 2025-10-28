from copy import deepcopy

class Node:         # Na razie same klucze, bez self.data
    def __init__(self, key):
        self.key = key

    def __hash__(self):
        return hash(self.key)
    
    def __eq__(self, other):
        return self.key == other.key
    
    def __repr__(self):
        return f"{self.key}"
    
class Matrix:
    def __init__(self, val = 0):    # Konstruktor alokuje pamięć na macierz o wymiarze zadanym przez użytkownika i gdy dodanie nowego elementu przepełni pamięć, przydzieli dwa razy więcej pamięci, trochę jak std::vector
        self.__list = []
        self.__nodes = []
        self.__filler = val

    def is_empty(self):
        return bool(len(self.__list))
    
    def insert_vertex(self, vertex):
        if vertex in self.__nodes:
            return None
        
        self.__nodes.append(vertex)

        for row in self.__list:
            row.append(self.__filler)

        self.__list.append([self.__filler for i in range(len(self.__list) + 1)])

    def get_vertex(self, vertex_id):
        return self.__nodes[vertex_id]
    
    def vertices(self):
        return self.__nodes
    
    def neighbours(self, vertex_id): # Jak indeks poza granicami to będzie błąd w self.__list[vertex_id] więc ręcznie nie muszę rzucać wyjątku
        if isinstance(vertex_id, int):
            return [(index, edge) for index in range(len(self.__nodes)) if (edge := self.__list[vertex_id][index]) != self.__filler] 

        vertex_id = self.__nodes.index(vertex_id)
        return [(index, edge) for index in range(len(self.__nodes)) if (edge := self.__list[vertex_id][index]) != self.__filler] 

    def insert_edge(self, vertex1, vertex2, edge):
        if vertex1 not in self.__nodes:
            self.insert_vertex(vertex1)
        if vertex2 not in self.__nodes:
            self.insert_vertex(vertex2)
        
        vertex1_id = self.__nodes.index(vertex1)
        vertex2_id = self.__nodes.index(vertex2)

        self.__list[vertex1_id][vertex2_id] = self.__list[vertex2_id][vertex1_id] = edge

    def delete_vertex(self, vertex):
        vertex_id = self.__nodes.index(vertex)    # Jeżeli nie ma vertex to rzuca wyjątek i koniec

        for row in self.__list:
            row.pop(vertex_id)

        self.__list.pop(vertex_id)     # Jeżeli lista pusta to nie dojdzie do tej linijki egzekucja kodu bo się wykrzaczy w pierwszej linijce
        self.__nodes.pop(vertex_id)

    def delete_edge(self, vertex1, vertex2):
        vertex1_id = self.__nodes.index(vertex1) # Brak węzła rzuci wyjątek
        vertex2_id = self.__nodes.index(vertex2)

        self.__list[vertex1_id][vertex2_id] = self.__list[vertex2_id][vertex1_id] = self.__filler

    def incidence_matrix(self):
        return deepcopy(self.__list)

class MatrixOperations:   # Macierz o fixed-size wymiarach
    def __init__(self, shape: tuple = (1, 1)):
        if isinstance(shape, tuple):
            self.__matrix = [[0] * shape[1] for i in range(shape[0])]
        else:
            self.__matrix = shape.incidence_matrix()

    def __setitem__(self, index, row):
        self.__matrix[index] = row

    def __getitem__(self, index):
        return self.__matrix[index]
    
    def shape(self):
        return (len(self.__matrix), len(self.__matrix[0]))

    def transpoze(self):
        res = MatrixOperations((m := self.shape()[1], n := self.shape()[0]))

        for i in range(n):
            for j in range(m):
                res[j][i] = self[i][j]

        return res

    def __mul__(self, other):
        if self.shape()[1] != other.shape()[0]:
            raise ValueError('Wrong dimensions!')
        
        n, k = self.shape()
        k, m = other.shape()

        res = MatrixOperations((n, m))

        for i in range(n):
            for j in range(m):
                for index in range(k):
                    res[i][j] += self[i][index] * other[index][j]

        return res
    
    def __eq__(self, other):
        try:
            return all([self.__matrix[i] == other.__matrix[i] for i in range(self.shape()[0])])
        except IndexError:
            return False

    def neighbours(self, vertex_id):
        return [(index, edge) for index in range(len(self.__matrix)) if (edge := self.__matrix[vertex_id][index]) != 0]

def create_M0(G: MatrixOperations, P: MatrixOperations):
    res = MatrixOperations((height := P.shape()[0], width :=  G.shape()[0]))

    for i in range(height):
        for j in range(width):
            res[i][j] = 0 if sum(P[i]) > sum(G[j]) else 1

    return res

def prune(M, G, P):
    changed = True
    while changed:
        changed = False
        for i in range(M.shape()[0]):
            for j in range(M.shape()[1]):
                if M[i][j] != 1:
                    continue
                
                for x, _ in P.neighbours(i):
                    try:
                        for y, _ in G.neighbours(j):
                            if M[x][y] == 1:
                                raise ValueError
                    except ValueError:
                        pass
                    else:
                        M[i][j] = 0
                        changed = True

def ullman_I(UsedColumns, CurrentRow, M, G, P, Solutions = 0, Calls = 0):
    Calls += 1
    
    if CurrentRow == (n := M.shape()[0]):
        if P == M * (M * G).transpoze():
            return Solutions + 1, Calls
        else:
            return Solutions, Calls

    for column_id in range(m := M.shape()[1]):
        if UsedColumns[column_id] is False:
            UsedColumns[column_id] = True

            M[CurrentRow] = [0 for i in range(m)]
            M[CurrentRow][column_id] = 1

            Solutions, Calls = ullman_I(UsedColumns, CurrentRow + 1, M, G, P, Solutions, Calls)
            UsedColumns[column_id] = False

    return Solutions, Calls

def ullman_II(UsedColumns, CurrentRow, M, G, P, Solutions = 0, Calls = 0):
    Calls += 1
    
    if CurrentRow == (n := M.shape()[0]):
        if P == M * (M * G).transpoze():
            return Solutions + 1, Calls
        else:
            return Solutions, Calls

    MCopy = deepcopy(M)

    for column_id in range(m := M.shape()[1]):
        if UsedColumns[column_id] is False and M[CurrentRow][column_id] != 0:
            UsedColumns[column_id] = True

            MCopy[CurrentRow] = [0 for i in range(m)]
            MCopy[CurrentRow][column_id] = 1

            Solutions, Calls = ullman_II(UsedColumns, CurrentRow + 1, MCopy, G, P, Solutions, Calls)
            UsedColumns[column_id] = False

    return Solutions, Calls

def ullman_III(UsedColumns, CurrentRow, M, G, P, Solutions = 0, Calls = 0):
    Calls += 1
    
    if CurrentRow == M.shape()[0]:
        if P == M * (M * G).transpoze():
            return Solutions + 1, Calls
        else:
            return Solutions, Calls

    MCopy = deepcopy(M)
    prune(MCopy, G, P)

    for column_id in range(m := M.shape()[1]):
        if UsedColumns[column_id] is False and M[CurrentRow][column_id] != 0:
            UsedColumns[column_id] = True

            MCopy[CurrentRow] = [0 for i in range(m)]
            MCopy[CurrentRow][column_id] = 1

            Solutions, Calls = ullman_III(UsedColumns, CurrentRow + 1, MCopy, G, P, Solutions, Calls)
            UsedColumns[column_id] = False

    return Solutions, Calls

def main():
    graph_G = [ ('A','B',1), ('B','F',1), ('B','C',1), ('C','D',1), ('C','E',1), ('D','E',1)]
    graph_P = [ ('A','B',1), ('B','C',1), ('A','C',1)]

    G = Matrix()
    P = Matrix()

    for (v1, v2, edge) in graph_G:
        G.insert_edge(Node(v1), Node(v2), edge)

    for (v1, v2, edge) in graph_P:
        P.insert_edge(Node(v1), Node(v2), edge)

    P = MatrixOperations(P)
    G = MatrixOperations(G)
    M = MatrixOperations((P.shape()[0], G.shape()[0]))
    M0 = create_M0(G, P)

    print(ullman_I([False for i in range(G.shape()[0])], 0, deepcopy(M), G, P))
    print(ullman_II([False for i in range(G.shape()[0])], 0, deepcopy(M0), G, P))
    print(ullman_III([False for i in range(G.shape()[0])], 0, deepcopy(M0), G, P))

if __name__ == '__main__':
    main()