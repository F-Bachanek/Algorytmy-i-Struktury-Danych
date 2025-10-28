import polska

class Node:         # Na razie same klucze, bez self.data
    def __init__(self, key):
        self.key = key

    def __hash__(self):
        return hash(self.key)
    
    def __eq__(self, other):
        return self.key == other.key
    
    def __repr__(self):
        return self.key

class Dictionary:          # Jest to implementacja grafu nieskierowanego, stąd niektóre metody nie działałyby dla grafu skierowanego
    def __init__(self):
        self.__list = {}

    def is_empty(self):
        return bool(len(self.__list))
    
    def insert_vertex(self, vertex):
        if vertex in self.__list.keys():
            raise ValueError('Vertex already in the graph!')
        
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
    
class Matrix:
    def __init__(self, val = 0):    # Konstruktor alokuje pamięć na macierz o wymiarze zadanym przez użytkownika i gdy dodanie nowego elementu przepełni pamięć, przydzieli dwa razy więcej pamięci, trochę jak std::vector
        self.__list = []
        self.__nodes = []
        self.__filler = val

    def is_empty(self):
        return bool(len(self.__list))
    
    def insert_vertex(self, vertex):
        if vertex in self.__nodes:
            raise ValueError('Object already in the graph!')
        
        self.__nodes.append(vertex)

        for row in self.__list:
            row.append(self.__filler)

        self.__list.append([self.__filler for i in range(len(self.__list) + 1)])

    def get_vertex(self, vertex_id):
        return self.__nodes[vertex_id]
    
    def vertices(self):
        return [i for i in range(len(self.__nodes))]
    
    def neighbours(self, vertex_id): # Jak indeks poza granicami to będzie błąd w self.__list[vertex_id] więc ręcznie nie muszę rzucać wyjątku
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
        vertex1_id = self.__nodes.index(vertex1) 
        vertex2_id = self.__nodes.index(vertex2)

        self.__list[vertex1_id][vertex2_id] = self.__list[vertex2_id][vertex1_id] = self.__filler

def test_Matrix():
    test = Matrix()

    for (v1, v2) in polska.graf:
        test.insert_edge(Node(v1), Node(v2), 1)

    test.delete_vertex(Node('K'))
    test.delete_edge(Node('W'), Node('E'))

    polska.draw_map(test)

def test_Dictionary():
    test = Dictionary()

    for (v1, v2) in polska.graf:
        test.insert_edge(Node(v1), Node(v2), 1)

    test.delete_vertex(Node('K'))
    test.delete_edge(Node('W'), Node('E'))

    polska.draw_map(test)

def main():
    test_Dictionary()
    test_Matrix()

if __name__ == '__main__':
    main()