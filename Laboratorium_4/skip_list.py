import random

class Node:
    def __init__(self, key, val, layers):
        self.val = val
        self.key = key
        self.next = [None for i in range(layers)]
        self.layers = layers

class SkipList:
    def __init__(self, max_layers):
        self.layers = max_layers
        self.head = Node(float('-inf'), None, max_layers)

    def search(self, key):
        current = self.head
        index = current.layers - 1

        while index >= 0:
            try:
                if current.next[index].key < key:
                    current = current.next[index]
                    index = current.layers - 1
                elif current.next[index].key == key:
                    return current.next[index].val
                else:    
                    index -= 1 
            except AttributeError:
                index -= 1
        return None        
        
    def insert(self, key, val):
        layers = self.__randomLevel()
        to_insert = Node(key, val, layers)
        
        current = self.head
        index = current.layers - 1
        rows = []

        while index >= 0:
            try:
                if current.next[index].key < key:
                    current = current.next[index]
                    index = current.layers - 1
                elif current.next[index].key == key:
                    current.next[index].val = val
                    return None
                else:                    
                    rows.append(current)
                    index -= 1 
            except AttributeError:
                rows.append(current)
                index -= 1
        
        for i in range(1, layers + 1):
            current = rows[-i]
            current.next[i - 1], to_insert.next[i - 1] = to_insert, current.next[i - 1]
    
    def delete(self, key):        
        current = self.head
        index = current.layers - 1
        rows = []

        while index >= 0:
            try:
                if current.next[index].key < key:
                    current = current.next[index]
                    index = current.layers - 1
                else:                    
                    rows.append(current)
                    index -= 1 
            except AttributeError:
                rows.append(current)
                index -= 1
        
        prev = rows[-1]
        found = rows[-1].next[0]
        if found is None:
            return None
        
        for i in range(1, found.layers + 1):
            current = rows[-i]
            current.next[i - 1] = found.next[i - 1]

    def __randomLevel(self, p = 0.5):
        lvl = 1   
        while random.random() < p and lvl < self.layers:
            lvl = lvl + 1
        return lvl
  
    def __str__(self):
        text  = ''
        current = self.head.next[0]

        while current is not None:
            text += f'{current.key} : {current.val}, '
            current = current.next[0]
        return f'[{text[:-2]}]'
    
    def displayList_(self):
        node = self.head.next[0]  # pierwszy element na poziomie 0
        keys = [ ]                        # lista kluczy na tym poziomie
        while node is not None:
            keys.append(node.key)
            node = node.next[0]

        for lvl in range(self.layers - 1, -1, -1):
            print(f"{lvl}  ", end=" ")
            node = self.head.next[lvl]
            idx = 0
            while node is not None:
                while node.key > keys[idx]:
                    print(end=5*" ")
                    idx += 1
                idx += 1
                print(f"{node.key:2d}:{node.val:2s}", end="")
                node = node.next[lvl]
            print()



def test1():
    random.seed(42)

    test = SkipList(5)

    keys = [i for i in range(1, 16)]
    values = [chr(i).upper() for i in range(ord('a'), ord('a') + 15)]
    
    for i in range(15):
        test.insert(keys[i], values[i])
    
    test.displayList_()

    print(test.search(2))   

    test.insert(2, 'Z')
    
    print(test.search(2))

    for i in range(5, 7 + 1):
        test.delete(i)

    print(test)

    test.insert(6, 'W')

    print(test)

def main():
    test1()

if __name__ == main():
    main()