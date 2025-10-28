from numpy import inf
from copy import deepcopy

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
        distance = {vertex : inf for vertex in COPY.__list.keys()}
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
            
            c_distance = inf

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

def printGraph(g):
    print("------GRAPH------")
    for v in g.vertices():
        print(v, end = " -> ")
        for (n, w) in g.neighbours(v):
            print(n, w, end=";")
        print()
    print("-------------------")   

def main():
    graf = [ ('A','B',4), ('A','C',1), ('A','D',4),
         ('B','E',9), ('B','F',9), ('B','G',7), ('B','C',5),
         ('C','G',9), ('C','D',3),
         ('D', 'G', 10), ('D', 'J', 18),
         ('E', 'I', 6), ('E', 'H', 4), ('E', 'F', 2),
         ('F', 'H', 2), ('F', 'G', 8),
         ('G', 'H', 9), ('G', 'J', 8),
         ('H', 'I', 3), ('H','J',9),
         ('I', 'J', 9)
        ]
    
    G = Dictionary()

    for (v1, v2, edge) in graf:
        G.insert_edge(Node(v1), Node(v2), edge)

    MST, length = G.minimum_spanning_tree()

    print(f"Długość: {length}")
    printGraph(MST)

if __name__ == '__main__':
    main()