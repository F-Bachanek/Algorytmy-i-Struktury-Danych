import cv2
import os
import matplotlib.pyplot as plt
import numpy as np
from copy import deepcopy

class Node:       
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __hash__(self):
        return hash((self.x, self.y))
    
    def __eq__(self, other):
        if isinstance(other, Node):
            return (self.x == other.x) and (self.y == other.y)
        else:
            return False
        
    def __repr__(self):
        return f"V({self.x}, {self.y})"
        
    def __str__(self):
        return f"{self.x, self.y}"

class Edge:
    def __init__(self, v1, v2):
        self.l = np.sqrt((v1.x - v2.x) ** 2 + (v1.y - v2.y) ** 2)
        dx = (v2.x - v1.x)
        dy = (v2.y - v1.y)
        try:
            if dx > 0:
                theta = np.arctan(dy / dx) % (2 * np.pi)
            else:
                theta = np.arctan(dy / dx) + np.pi
        except ZeroDivisionError:
            theta = np.pi / 2 if dy > 0 else np.pi * (3 / 2)
        self.theta = round(theta, 2)

    def __str__(self):
        return f"(L:{self.l:.2f}, Ph:{self.theta * (180 / np.pi):.1f})"
    
    def __repr__(self):
        return f"(L:{self.l:.2f}, Ph:{self.theta * (180 / np.pi):.1f})"

    def __eq__(self, other):
        return self.l == other.l and self.theta == other.theta

class BiometricGraph:          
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
            self.__list[v].pop(vertex, None)
            
        self.__list.pop(vertex, None)

    def neighbours(self, vertex_id):          
        return self.__list[vertex_id].items()
    
    def vertices(self):
        return self.__list.keys()
        
    def __eq__(self, other):
        if isinstance(other, BiometricGraph):
            return self.__list == other.__list
        else:
            return False
    
    def get_edge(self, vertex1_id, vertex2_id):
        return self.__list[vertex1_id][vertex2_id]

    def plot_graph(self, v_color, e_color):
      for v1 in self.vertices():
            plt.scatter(v1.x, v1.y, c=v_color)
            for (v2, _) in self.neighbours(v1):
                plt.plot([v1.x, v2.x], [v1.y, v2.y], color=e_color)

    def edges(self):
        edges_list = []

        for v1 in self.vertices():
            for (v2, edge) in self.neighbours(v1):
                edges_list.append((v1, edge, v2))
        
        return edges_list

    def translate(self, v1, v2):
        copy = BiometricGraph()

        theta = self.get_edge(v1, v2).theta
        
        for (w1, edge, w2) in self.edges():
            l1 = np.sqrt((w1.x - v1.x) ** 2 + (w1.y - v1.y) ** 2)
            l2 = np.sqrt((w2.x - v1.x) ** 2 + (w2.y - v1.y) ** 2)

            dx, dy = w1.x - v1.x, w1.y - v1.y
            try:
                if dx > 0:
                    thetaV1 = np.arctan(dy / dx) % (2 * np.pi)
                else:
                    thetaV1 = np.arctan(dy / dx) + np.pi
            except ZeroDivisionError:
                thetaV1 = np.pi / 2 if dy > 0 else np.pi * (3 / 2)
            
            dx, dy = w2.x - v1.x, w2.y - v1.y
            try:
                if dx > 0:
                    thetaV2 = np.arctan(dy / dx) % (2 * np.pi)
                else:
                    thetaV2 = np.arctan(dy / dx) + np.pi
            except ZeroDivisionError:
                thetaV2 = np.pi / 2 if dy > 0 else np.pi * (3 / 2)

            V1 = Node(l1 * np.cos(thetaV1 - theta), l1 * np.sin(thetaV1 - theta))
            V2 = Node(l2 * np.cos(thetaV2 - theta), l2 * np.sin(thetaV2 - theta))

            copy.insert_edge(V1, V2, Edge(V1, V2))

        return copy

    def check_is_a_match(self, other, eps):
        C = 0
        used = []
        for v1 in self.vertices():
            for v2 in other.vertices():
                if v2 in used:
                    continue

                if np.sqrt((v1.x - v2.x) ** 2 + (v1.y - v2.y) ** 2) < eps:
                    used.append(v2)
                    C += 1
                    break

        return C

def printGraph(g):
    print("------GRAPH------")
    for v in g.vertices():
        print(v, end = " -> ")
        for (n, w) in g.neighbours(v):
            print(n, w, end=";")
        print()
    print("-------------------") 

def fill_biometric_graph_from_image(image, G):
    Y, X = image.shape

    for id_x in range(1, X - 1):   
        for id_y in range(1, Y - 1):   # Tutaj sobie analizuję obraz bez zewnętrznych pikseli, bo jeżeli takowy jest są
            if image[(Y - 1) - id_y, id_x] != 255:
                continue

            G.insert_vertex(central := Node(id_x, id_y))

            for index_x in range(-1, 2):
                for index_y in range(-1, 2):
                    if image[(Y - 1) - (id_y + index_y), (id_x + index_x)] != 255:
                        continue

                    neighbour = Node(id_x + index_x, id_y + index_y)
                    G.insert_edge(central, neighbour, Edge(central, neighbour))
                    G.insert_edge(neighbour, central, Edge(neighbour, central))

            G.delete_edge(central, central)

def unclutter_biometric_graph(G):
    to_remove = set()
    to_add = set()

    for vertex in G.vertices():
        if len(neighbours := G.neighbours(vertex)) == 2:
            continue
            
        for v, _ in neighbours:
            prev = vertex

            while len(G.neighbours(v)) == 2:
                to_remove.add(v)
                ((v1, _), (v2, _)) = G.neighbours(v)
                (v, prev) = (v1, v) if v1 != prev else (v2, v)
            
            to_add.add((v, vertex))
    
    for vertex in to_remove:
        G.delete_vertex(vertex)        

    for (v1, v2) in to_add:
        G.insert_edge(v1, v2, Edge(v1, v2))
        G.insert_edge(v2, v1, Edge(v2, v1))           

def merge_near_vertices(G, thr):
    to_merge = []

    for v1 in G.vertices():
        if any(v1 in v_list for v_list in to_merge):
            continue

        to_merge_inner = [v1]
        for v2 in G.vertices():
            if any((v2 in v_list for v_list in to_merge)) or np.sqrt((v1.x - v2.x) ** 2 + (v1.y - v2.y) ** 2) >= thr or v1 == v2:
                continue
            
            to_merge_inner.append(v2)
        to_merge.append(to_merge_inner)

    for v_list in to_merge:
        x_mean = y_mean = 0
        new_destinations = []

        for vertex in v_list:
            x_mean += vertex.x
            y_mean += vertex.y

            for (v, _) in G.neighbours(vertex):
                if v not in v_list:
                    new_destinations.append(v)

        x_mean //= len(v_list)
        y_mean //= len(v_list)

        for vertex in v_list:
            G.delete_vertex(vertex)

        G.insert_vertex(new := Node(x_mean, y_mean))

        for new_connection in new_destinations:
            G.insert_edge(new_connection, new, Edge(new_connection, new))
            G.insert_edge(new, new_connection, Edge(new, new_connection))

def biometric_graph_registration(G1, G2, Ni, eps):
    listSAB = []

    for (v1, edge1, v2) in G1.edges():
        for (w1, edge2, w2) in G2.edges():
            SAB = np.sqrt((edge1.l - edge2.l) ** 2 + (edge1.theta % np.pi - edge2.theta % np.pi) ** 2) / (0.5 * (edge1.l + edge2.l))
            listSAB.append(((v1, v2), SAB, (w1, w2)))

    listSAB = sorted(listSAB, key=lambda x: x[1])[:Ni]
    denom = np.sqrt(len(G1.vertices()) * len(G2.vertices()))
    min_dist = np.inf
    fit = (None, None)

    for (v1, v2), _, (w1, w2) in listSAB:
        C1 = G1.translate(v1, v2)
        C2 = G2.translate(w1, w2)

        C = C2.check_is_a_match(C1, eps)

        if (1 - C / denom) < min_dist:
            fit = (C1, C2)
            min_dist = 1 - C / denom

    return fit

def main():
    data_path = "./Images"
    img_level = "easy"
    img_list = [f for f in os.listdir(data_path) if os.path.isfile(os.path.join(data_path, f))]

    input_data = []
    for img_name in img_list:
        if img_name[-3:] == "png":
            if img_name.split('_')[-2] == img_level:
                print("Processing ", img_name, "...")

                img = cv2.imread(os.path.join(data_path, img_name))
                img_1ch = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                _, img_bin = cv2.threshold(img_1ch, 127, 255, cv2.THRESH_BINARY)

                
                graph = BiometricGraph()
                fill_biometric_graph_from_image(img_bin, graph)           
                unclutter_biometric_graph(graph)
                merge_near_vertices(graph, thr=5)
                input_data.append((img_name, graph))
                print("Saved!")

    for i in range(len(input_data)):
        for j in range(len(input_data)):
            graph1_input = input_data[i][1]
            graph2_input = input_data[j][1]

            graph1, graph2 = biometric_graph_registration(graph1_input, graph2_input, Ni=50, eps=10)

            plt.figure()
            graph1.plot_graph(v_color='red', e_color='green')

            graph2.plot_graph(v_color='gold', e_color='blue')
            plt.title('Graph comparison')
            plt.show()
    
if __name__ == "__main__":
    main()    