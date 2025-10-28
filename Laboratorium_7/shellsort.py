from random import randint
from time import perf_counter
from copy import deepcopy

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

def insertionsort(array):
    size = len(array)
    for i in range(1, size):
        current = array[i]
        j =  i - 1      
        while j >= 0 and array[j] > current:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = current

def shellsort(array):
    size = len(array)
    threshold = size / 3
    gap = 1

    while gap < threshold:
        gap = gap * 3 + 1
    gap = int((gap - 1) / 3)

    while gap:
        for i in range(gap, size):
            current = array[i]
            j = i - gap
            while j >= 0 and array[j] > current:
                array[j + gap] = array[j]
                j -= gap
            array[j + gap] = current
        gap = gap // 3

def test1():
    arg = [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]
    arg = [Node(key,val) for key, val in arg]
    arg_sorted = sorted(arg)

    shell_sorted = deepcopy(arg)
    shellsort(shell_sorted)
    print(shell_sorted)
    print('STABILNY (Ale nie w ogólności!)' if shell_sorted == arg_sorted else 'NIESTABILNY')

    insertion_sorted = deepcopy(arg)
    insertionsort(insertion_sorted)
    print(insertion_sorted)
    print('STABILNY' if insertion_sorted == arg_sorted else 'NIESTABILNY')

def test2():
    test = [randint(0, 99) for i in range(int(1e4))]

    shell_sorted = deepcopy(test)
    t_start = perf_counter()
    shellsort(shell_sorted)
    t_stop = perf_counter()
    print('Czas sortowanie shellsortem: {0:.4f} ms.'.format((t_stop - t_start) * 1000))

    heap_sorted = deepcopy(test)
    t_start = perf_counter()
    heap = Heap(heap_sorted)
    heap.heapsort()
    t_stop = perf_counter()
    print('Czas sortowanie heapsortem: {0:.4f} ms.'.format((t_stop - t_start) * 1000))
    
    insertion_sorted = deepcopy(test)
    t_start = perf_counter()
    insertionsort(insertion_sorted)
    t_stop = perf_counter()
    print('Czas sortowanie insertionsortem: {0:.4f} ms.'.format((t_stop - t_start) * 1000))

def main():
    test1()
    test2()

if __name__ == '__main__':
    main()