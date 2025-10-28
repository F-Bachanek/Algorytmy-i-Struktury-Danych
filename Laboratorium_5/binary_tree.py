class Node:
    def __init__(self, key = None, val = None):
        self.left = None
        self.right = None
        self.key = key
        self.val = val

class BST:
    def __init__(self):
        self.__root = None
   
    def search(self, key):
        return self.__search(self.__root, key)

    def __search(self, current, key):
        if current is None:
            return None
        elif current.key > key:
            return self.__search(current.left, key)
        elif current.key < key:
            return self.__search(current.right, key)
        else:
            return current.val
    
    def insert(self, key, val):
        self.__root = self.__insert(self.__root, key, val)

    def __insert(self, node, key, val):
        if node is None:
            return Node(key, val)
        elif node.key < key:
            node.right = self.__insert(node.right, key, val)
        elif node.key > key:
            node.left = self.__insert(node.left, key, val)
        else:
            node.val = val
        return node

    def delete(self, key):
        self.__root = self.__delete(self.__root, key)

    def __delete(self, node, key):
        if node is None:
            return None
        elif node.key < key:
            node.right = self.__delete(node.right, key)
        elif node.key > key:
            node.left = self.__delete(node.left, key)               
        elif node.left is None:
            return node.right
        elif node.right is None:
            return node.left
        else:
            current = node.right

            while current.left is not None:
                current = current.left

            node.key, node.val = current.key, current.val
            node.right = self.__delete(node.right, node.key)
        return node
    
    def height(self):
        return self.__height(self.__root)

    def __height(self, node):
        if node is None:
            return 0
        else:
            left_height = 1 + self.__height(node.left)
            right_hight = 1 + self.__height(node.right)
            return max(left_height, right_hight)

    def horizontal(self):
        pairs = {}
        self.__horizontal(pairs, self.__root)

        text = ''
        for key in sorted(pairs):
            text += f'{key} {pairs[key]},'

        print(text)

    def __horizontal(self, map, node):
        if node is None:
            return None
        else:
            map[node.key] = node.val
            self.__horizontal(map, node.right)
            self.__horizontal(map, node.left)
        
    def print_tree(self):
        print("==============")
        self.__print_tree(self.__root, 0)
        print("==============")

    def __print_tree(self, node, lvl):
        if node is not None:
            self.__print_tree(node.right, lvl+5)

            print()
            print(lvl*" ", node.key, node.val)
     
            self.__print_tree(node.left, lvl+5)    
        
def test1():
    bst = BST()

    ints = [50, 15, 62, 5, 20, 58, 91, 3, 8, 37, 60, 24]
    chars = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']

    for i in range(len(ints)):
        bst.insert(ints[i], chars[i])

    bst.print_tree()

    bst.horizontal()

    print(bst.search(24))

    bst.insert(20, 'AA')
    bst.insert(6, 'M')

    bst.delete(62)

    bst.insert(59, 'N')
    bst.insert(100, 'P')

    bst.delete(8)
    bst.delete(15)

    bst.insert(55, 'R')

    bst.delete(50)
    bst.delete(5)
    bst.delete(24)

    print(bst.height())

    bst.horizontal()

    bst.print_tree()

def main():
    test1()

if __name__ == main():
    main()