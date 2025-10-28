import numpy as np
from copy import deepcopy
import cv2
import matplotlib.pyplot as plt

class Node:         
    def __init__(self, key, colour = None):
        self.key = key
        self.colour = colour
       
    def __hash__(self):
        return hash(self.key)
    
    def __eq__(self, other):
        return self.key == other.key
    
    def __repr__(self):
        return f'{self.key}'

class Dictionary:          # Jest to implementacja grafu nieskierowanego, stąd niektóre metody nie działałyby dla grafu skierowanego
    def __init__(self):
        self.__list = {}

    def is_empty(self):
        return bool(len(self.__list))
    
    def insert_vertex(self, vertex):
        if vertex in self.__list.keys():
            return None
        
        self.__list[vertex] = {}

    def insert_edge(self, vertex1, vertex2, edge):
        if vertex1 not in self.__list.keys():
            self.__list[vertex1] = {}
        if vertex2 not in self.__list.keys():
            self.__list[vertex2] = {}
        
        self.__list[vertex1][vertex2] = edge 
        self.__list[vertex2][vertex1] = edge

    def delete_edge(self, vertex1, vertex2):
        try:
            self.__list[vertex1].pop(vertex2)
            self.__list[vertex2].pop(vertex1)
        except:
            pass

    def delete_vertex(self, vertex):
        for v in self.__list.get(vertex, {}).keys():
            self.__list[v].pop(vertex)

        self.__list.pop(vertex, None)

    def neighbours(self, vertex_id):
        if vertex_id not in self.__list:
            raise KeyError('No vertex in the graph with matching id!')
        
        return self.__list[vertex_id].items()
    
    def vertices(self):
        return self.__list.keys()

    def get_vertex(self, vertex_id):
        return vertex_id
    
    def minimum_spanning_tree(self):
        MST = Dictionary()
        COPY = deepcopy(self)   # Żeby tworzenie MST nie zmieniało grafu dla którego zostało to wywołane

        intree = {vertex : False for vertex in COPY.__list.keys()}
        distance = {vertex : np.inf for vertex in COPY.__list.keys()}
        parent = {vertex : None for vertex in COPY.__list.keys()}

        current = list(COPY.__list.keys())[0]     # Dla pustego się wywali
        MST.insert_vertex(current)
        length = 0

        while intree[current] == False:  
            intree[current] = True
            
            for (key, dist) in COPY.neighbours(current):
                if (dist < distance[key]) and key not in MST.__list:
                    distance[key] = dist
                    parent[key] = current
            
            c_distance = np.inf

            for v in COPY.__list.keys():
                if intree[v] == True:
                    continue
                if distance[v] < c_distance:
                    current = v
                    c_distance = distance[current]

            edge_weight = COPY.__list[current][parent[current]]
            MST.insert_edge(current, parent[current], edge_weight)
            length = (length + edge_weight) if intree[current] == False else length

        return (MST, length)
    
    def __str__(self):
        return str(self.__list)
    
    def max_edge(self):
        v1_max = None
        v2_max = None
        length = 0

        for v1 in self.__list.keys():
            for v2 in self.__list[v1].keys():
                if (c := self.__list[v1][v2]) > length:
                    v1_max = v1
                    v2_max = v2
                    length = c
        
        if v1_max is None or v2_max is None:
            raise ValueError('Not enough vertices in the graph!')

        return (v1_max, v2_max, length)

def BFS(Graph, starting_vertex):
    first = starting_vertex
    queue = [first]
    visited = [first]

    while queue: # Tylko pusta lista ma wartość logiczną 0
        v = queue.pop(0)

        if v not in visited:
            visited.append(v)

        for (vertex, _) in Graph.neighbours(v):
            if vertex not in visited:
                queue.append(vertex)

    return visited

def printGraph(g):
    print("------GRAPH------")
    for v in g.vertices():
        print(v, end = " -> ")
        for (n, w) in g.neighbours(v):
            print(n, w, end=";")
        print()
    print("-------------------")   

def main():
    image = cv2.imread('sample.png', cv2.IMREAD_GRAYSCALE).astype(int)

    graph = Dictionary()
    X, Y = image.shape
    
    for i in range(1, X - 1):
        for j in range(1, Y - 1):
            for id_x in range(-1, 2):
                for id_y in range(-1, 2):
                    v1 = Node(X * i + j, colour=image[i][j])
                    v2 = Node(X * (i + id_x) + (j + id_y), colour=image[i + id_x][j + id_y])
                    graph.insert_edge(v1, v2, abs(v1.colour - v2.colour))
            graph.delete_edge(Node(X * i + j), Node(X * i + j))

    (MST, length) = graph.minimum_spanning_tree()
    v1, v2, _ = MST.max_edge()
    MST.delete_edge(v1, v2)

    IS = np.zeros((X, Y), dtype='uint8')
    
    order1 = BFS(MST, v1)
    order2 = BFS(MST, v2)

    for v in order1:
        j = v.key % X
        i = (v.key - j) // X
        IS[i][j] = 50

    for v in order2:
        j = v.key % X
        i = (v.key - j) // X
        IS[i][j] = 220

    plt.imshow(IS, cmap='grey', vmin=0, vmax=255)
    plt.axis('off')
    plt.show()

if __name__ == '__main__':
    main()