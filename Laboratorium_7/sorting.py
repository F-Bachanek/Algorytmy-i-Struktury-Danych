from random import random
from time import perf_counter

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
        return f'{self.__priority} : {self.__data}'
    
    def __eq__(self, other):
        return self.__priority == other.__priority and self.__data == other.__data

class Heap:
    def __init__(self, to_sort = None):
        if to_sort is None:
            self.__list = []
            self.__size = 0
        else:
            self.__list = to_sort
            self.__size = len(to_sort)
            
            for i in range(self.parent(self.__size - 1), -1, -1):
                self.__keep_it_heap(i)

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
    
    def heapsort(self):
        for i in range(self.__size - 1):
            self.dequeue()
        return self.__list

def swap(array):
    size = len(array)
    for i in range(0, size):
        small = i
        for j in range(i, size):
            if array[j] < array[small]:
                small = j
        array[small], array[i] = array[i], array[small]

def shift(array):
    size = len(array)
    for i in range(0, size):
        small = i
        for j in range(i, size):
            if array[j] < array[small]:
                small = j
        array.insert(i, array.pop(small))

def test1():
    arg = [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]
    arg = [Node(key,val) for key, val in arg]
    arg_sorted = sorted(arg)
    test = Heap(arg)

    test.print_tab()
    test.print_tree(0,0)

    heapsorted = test.heapsort()
    print(heapsorted)
    print('STABILNY' if arg_sorted == heapsorted else 'NIESTABILNY')

    arg = [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]
    arg = [Node(key,val) for key, val in arg]
    swap(arg)
    print(arg)
    print('STABILNY' if arg_sorted == arg else 'NIESTABILNY')

    arg = [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]
    arg = [Node(key,val) for key, val in arg]
    shift(arg)
    print(arg)
    print('STABILNY' if arg_sorted == arg else 'NIESTABILNY')

def test2():
    arg = [int(random() * 100) for i in range(int(1e4))]


    copy = arg[:]
    t_start = perf_counter()
    heap = Heap(copy)
    heap.heapsort()
    t_stop = perf_counter()

    print('Czas obliczeń: {0:.7f}'.format(t_stop - t_start))

    copy = arg[:]
    t_start = perf_counter()
    swap(copy)
    t_stop = perf_counter()
    print('Czas obliczeń: {0:.7f}'.format(t_stop - t_start))

    copy = arg[:]
    t_start = perf_counter()
    shift(copy)
    t_stop = perf_counter()
    print('Czas obliczeń: {0:.7f}'.format(t_stop - t_start))

def main():
    test_id = int(input('Podaj nr testu: '))

    if test_id == 1:
        test1()
    elif test_id == 2:
        test2()
    else:
        raise ValueError('Brak testu o podanym numerze!')

if __name__ == main():
    main()