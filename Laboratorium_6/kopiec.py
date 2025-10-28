class Node:
    def __init__(self, priority, data):
        self.__data = data
        self.__priority = priority

    def __gt__(self, other):
        return self.__priority > other.__priority
    
    def __lt__(self, other):
        return self.__priority < other.__priority
    
    def __str__(self):
        return f'{self.__priority} : {self.__data}'
    
    def __repr__(self):
        return f'Node({self.__priority}, {self.__data})'

class Heap:
    def __init__(self):
        self.__list = []
        self.__size = 0

    def parent(self, index):
        return (index - 1) // 2 
    
    def left(self, index):
        return 2 * index + 1
    
    def right(self, index):
        return 2 * index + 2
    
    def is_empty(self):
        return self.__size == 0
    
    def peek(self):
        return None if self.is_empty() else self.__list[0]

    def print_tab(self):
        print('{', end=' ')
        print(*self.__list[:self.__size], sep=', ', end = ' ')
        print( '}')

    def print_tree(self, idx, lvl):
        if idx < self.__size:           
            self.print_tree(self.right(idx), lvl + 1)
            print(2 * lvl * '  ', self.__list[idx] if self.__list[idx] else None)           
            self.print_tree(self.left(idx), lvl + 1)

    def enqueque(self, elem):
        try:
            self.__list[self.__size] = elem
        except IndexError:
            self.__list.append(elem)

        self.__size += 1
        index = self.__size - 1

        while (self.__list[parent_index := self.parent(index)] < self.__list[index]) and (index > 0):
            self.__list[parent_index], self.__list[index] = self.__list[index], self.__list[parent_index]
            index = parent_index
    
    def __keep_it_heap(self, index):
        right, left = self.right(index), self.left(index)
        new_index = index

        if right < self.__size and self.__list[right] > self.__list[index]:
            new_index = right

        if left < self.__size and self.__list[left] > self.__list[new_index]:
            new_index = left

        if new_index != index:
            self.__list[new_index], self.__list[index] = self.__list[index], self.__list[new_index]
            self.__keep_it_heap(new_index)

    def dequeue(self):
        if self.is_empty(): 
            return None
        
        to_return = self.__list[0]
        self.__list[0], self.__list[self.__size - 1] = self.__list[self.__size - 1], self.__list[0]
        self.__size -= 1

        self.__keep_it_heap(0)
        return to_return
    
def test1():
    test = Heap()

    list1 = [7,5,1,2,5,3,4,8,9]
    list2 = 'GRYMOTYLA'

    for i in range(9):
        test.enqueque(Node(list1[i], list2[i]))

    test.print_tree(0,0)
    test.print_tab()

    first = test.dequeue()

    print(test.peek())
    
    test.print_tab()

    print(first)

    while True:
        val = test.dequeue()
        if val is None:
            break
        print(val)
    
    test.print_tab()

def main():
    test1()

if __name__ == main():
    main()