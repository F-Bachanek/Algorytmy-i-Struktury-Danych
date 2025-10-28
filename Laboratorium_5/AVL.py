class Node:
    def __init__(self, key = None, val = None):
        self.left = None
        self.right = None
        self.key = key
        self.val = val
        self.height = 1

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
    
    def __left_rotate(self, parent):
        right_child = parent.right
        right_grandchild = right_child.left

        parent.right = right_grandchild
        right_child.left = parent
        right_child.height += 1
        right_child.left.height -= 1

        return right_child
    
    def __right_rotate(self, parent):
        left_child = parent.left
        left_grandchild = left_child.right

        parent.left = left_grandchild
        left_child.right = parent
        left_child.height += 1
        left_child.right.height -= 1

        return left_child

    def __diff(self, node):
        try:
            left = node.left.height
        except AttributeError:
            left = 0
        try:
            right = node.right.height
        except AttributeError:
            right = 0
        return left - right 

    def __balance(self, node):
        diff = self.__diff(node)
        try:
            diff_right = self.__diff(node.right)
        except AttributeError:
            diff_right = 0
        try:
            diff_left = self.__diff(node.left)
        except AttributeError:
            diff_left = 0
                
        if diff == -2 and diff_right <= 0:
            node = self.__left_rotate(node)
        elif diff == -2 and diff_right > 0:
            node.right = self.__right_rotate(node.right)
            node = self.__left_rotate(node)
        elif diff == 2 and diff_left >= 0:
            node = self.__right_rotate(node)
        elif diff == 2 and diff_left < 0:
            node.left = self.__left_rotate(node.left)
            node = self.__right_rotate(node)
        return node
    
    def insert(self, key, val):
        self.__root = self.__insert(self.__root, key, val)

    def __insert(self, node, key, val):
        if node is None:
            return Node(key, val)
        elif node.key < key:
            node.right = self.__insert(node.right, key, val)
            node = self.__balance(node)
            node.height = self.__height(node)
        elif node.key > key:
            node.left = self.__insert(node.left, key, val)
            node = self.__balance(node)
            node.height = self.__height(node)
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
            node = self.__balance(node)
            node.height = self.__height(node)
        elif node.key > key:
            node.left = self.__delete(node.left, key)
            node = self.__balance(node)
            node.height = self.__height(node)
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
            node = self.__balance(node)
            node.height = self.__height(node)
        return node
    
    def height(self):
        return self.__height(self.__root)

    def __height(self, node):
        if node is None:
            return 0
        try:
            right = node.right.height
        except AttributeError:
            right = 0
        try:
            left = node.left.height
        except AttributeError:
            left = 0
        return max(left, right) + 1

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

    dictionary = {50:'A', 15:'B', 62:'C', 5:'D', 2:'E', 1:'F', 11:'G', 100:'H', 7:'I', 6:'J', 55:'K', 52:'L', 51:'M', 57:'N', 8:'O', 9:'P', 10:'R', 99:'S', 12:'T'}

    for key, val in dictionary.items():
        bst.insert(key, val)

    bst.print_tree()
    bst.horizontal()

    print(bst.search(10))

    bst.delete(50)
    bst.delete(52)
    bst.delete(11)
    bst.delete(57)
    bst.delete(1)
    bst.delete(12)

    bst.insert(3,'AA')
    bst.insert(4,'BB')

    bst.delete(7)
    bst.delete(8)

    bst.print_tree()
    bst.horizontal()

def main():
    test1()

if __name__ == main():
    main()