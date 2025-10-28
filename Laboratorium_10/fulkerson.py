import numpy as np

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
        return f"Node({self.key})"
        
    def __str__(self):
        return str(self.key)

class Edge:
    def __init__(self, capacity, is_residual: bool):
        self.capacity = 0 if is_residual else capacity
        self.flow = 0
        self.residual_volume = 0 if is_residual else capacity
        self.flag = is_residual

    def __repr__(self):
        return f"{self.capacity}, {self.flow}, {self.residual_volume}, {self.flag}"

class Dictionary:          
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

    def delete_edge(self, vertex1, vertex2):
        try:
            self.__list[vertex1].pop(vertex2)
        except:
            pass

    def delete_vertex(self, vertex):
        for v in self.__list.keys():
            v.pop(vertex, None)
            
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
    
    def get_edge(self, vertex1_id, vertex2_id):
        return self.__list[vertex1_id][vertex2_id]

    def BST(self, start = None, goal = None):
        if start is None:
            current = self.vertices()[0]
        else:
            current = start
    
        visited = [current]
        parent = {}
        queue = [current]

        while queue and (current != goal):
            current = queue.pop(0)

            for (neighbour, edge) in self.neighbours(current):
                if neighbour not in visited and edge.residual_volume > 0:
                    queue.append(neighbour)
                    visited.append(neighbour)
                    parent[neighbour] = current

        return parent
    
    def calculate_smallest_capacity(self, start, goal, parent):
        if parent.get(goal, None) is None:
            return None

        current = goal
        min_residual = np.inf

        while current != start:
            if (residual := self.get_edge(parent[current], current).residual_volume) < min_residual:
                min_residual = residual
            current = parent[current]

        return min_residual
    
    def augment_path(self, start, goal, min_residual, parent):
        current = goal

        while current != start:
            p2c = self.get_edge(parent[current], current)
            c2p = self.get_edge(current, parent[current])

            p2c.residual_volume -= min_residual
            c2p.residual_volume += min_residual

            if p2c.flag is False:
                p2c.flow += min_residual
            else:
                c2p.flow -= min_residual

            current = parent[current]

    def fulkerson(self, start, goal):
        res = 0

        parent = self.BST(start, goal)
        min_residual = self.calculate_smallest_capacity(start, goal, parent)

        while min_residual is not None:
            res =  res + min_residual
            self.augment_path(start, goal, min_residual, parent)
            parent = self.BST(start, goal)
            min_residual = self.calculate_smallest_capacity(start, goal, parent)

        return res

    def absolute_flow(self, node):
        flow = 0

        for _, edge in self.neighbours(node):
            if not edge.flag:
                flow += edge.flow
        
        return flow

def printGraph(g):
    print("------GRAPH------")
    for v in g.vertices():
        print(v, end = " -> ")
        for (n, w) in g.neighbours(v):
            print(n, w, end=";")
        print()
    print("-------------------") 

def main():
    graf_0 = [ ('s','u',2), ('u','t',1), ('u','v',3), ('s','v',1), ('v','t',2)]
    graf_1 = [ ('s', 'a', 16), ('s', 'c', 13), ('a', 'c', 10), ('a', 'b', 12), ('b', 'c', 9), ('b', 't', 20), ('c', 'd', 14), ('d', 'b', 7), ('d', 't', 4)]
    graf_2 = [ ('s', 'a', 3), ('s', 'c', 3), ('a', 'b', 4), ('b', 's', 3), ('b', 'c', 1), ('b', 'd', 2), ('c', 'e', 6), ('c', 'd', 2), ('d', 't', 1), ('e', 't', 9)]
    graf_3 = [('s', 'a', 3), ('s', 'd', 2), ('a', 'b', 4), ('b', 'c', 5), ('c', 't', 6), ('a', 'f', 3),  ('f', 't', 3), ('d', 'e', 2), ('e','f',2)]

    G0 = Dictionary()
    for (v1, v2, edge) in graf_0:
        G0.insert_edge(Node(v1), Node(v2), Edge(edge, False))
        G0.insert_edge(Node(v2), Node(v1), Edge(edge, True))
    print(G0.fulkerson(Node('s'), Node('t')))
    printGraph(G0)
    print(G0.absolute_flow(Node('u')))

    G1 = Dictionary()
    for (v1, v2, edge) in graf_1:
        G1.insert_edge(Node(v1), Node(v2), Edge(edge, False))
        G1.insert_edge(Node(v2), Node(v1), Edge(edge, True))
    print(G1.fulkerson(Node('s'), Node('t')))
    printGraph(G1)
    print(G1.absolute_flow(Node('a')))

    G2 = Dictionary()
    for (v1, v2, edge) in graf_2:
        G2.insert_edge(Node(v1), Node(v2), Edge(edge, False))
        G2.insert_edge(Node(v2), Node(v1), Edge(edge, True))
    print(G2.fulkerson(Node('s'), Node('t')))
    printGraph(G2)
    print(G2.absolute_flow(Node('a')))

    G3 = Dictionary()
    for (v1, v2, edge) in graf_3:
        G3.insert_edge(Node(v1), Node(v2), Edge(edge, False))
        G3.insert_edge(Node(v2), Node(v1), Edge(edge, True))
    print(G3.fulkerson(Node('s'), Node('t')))
    printGraph(G3)
    print(G3.absolute_flow(Node('a')))

if __name__ == '__main__':
    main()