import polska
from copy import deepcopy

class Node:         # Na razie same klucze, bez self.data
    def __init__(self, key):
        self.key = key

    def __hash__(self):
        return hash(self.key)
    
    def __eq__(self, other):
        if isinstance(other, Node):
            return self.key == other.key
        else:
            return False
        
    def __repr__(self):
        return self.key
        
    def __str__(self):
        return str(self.key)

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
        return list(self.__list.keys())

    def get_vertex(self, vertex_id):
        return vertex_id
        
    def __eq__(self, other):
        if isinstance(other, Dictionary):
            return self.__list == other.__list
        else:
            return False
    

def colouring(Graph, method: str = 'DFS'):
    if method == 'DFS':
        visited = DFS(Graph)
    elif method == 'BFS':
        visited = BFS(Graph)
    else:
        raise ValueError(r'Incorrect searching method! Has to be either "DFS" or "BFS" ')        

    colours = {}

    for v in visited:
        coloured_neighbours = [colours.get(str(neighbour), None) for (neighbour,_) in Graph.neighbours(v)] 

        colour = 0
        while colour in coloured_neighbours:
            colour += 1

        colours[str(v)] = colour
    
    return colours

def BFS(Graph):
    first = Graph.vertices()[0]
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

def DFS(Graph):
    first = Graph.vertices()[0]
    S = [first]
    visited = []

    while S:
        v = S.pop()

        if v not in visited:
            visited.append(v)
            for (vertex, _) in Graph.neighbours(v):
                S.append(vertex)

    return visited

def main():
    test_id = int(input("Podaj nr testu (1 - BFS, 2 - DFS\n"))
    
    mapa = Dictionary()

    for w in polska.polska:
        mapa.insert_vertex(Node(w[2]))
    
    for (v1, v2) in polska.graf:
        mapa.insert_edge(Node(v1), Node(v2), 1)

    if test_id == 1:
        colours = colouring(mapa, 'BFS')
        polska.draw_map(mapa, colours.items())
    elif test_id == 2:
        colours = colouring(mapa, 'DFS')
        polska.draw_map(mapa, colours.items())
    
if __name__ == '__main__':
    main()