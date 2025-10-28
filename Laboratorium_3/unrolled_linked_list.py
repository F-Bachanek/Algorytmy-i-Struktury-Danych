MaxElems = 6

class Node:
    def __init__(self, arr = None):
        if arr is None:
            arr = []
        
        self.next = None
        self.count = len(arr)

        arr.extend([None for i in range(MaxElems - len(arr))])

        self.array = arr

class UnrolledList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.abs_count = 0
        
    def get(self, index):
        if index > (self.abs_count - 1) or self.head is None:
            raise IndexError('Index out of bounds!')

        current = self.head
        while (index + 1) > current.count:
            index -= current.count
            current = current.next

        return current.array[index]

    def insert(self, val, index = None):
        if index is None:
            index = self.abs_count
        
        if self.head is None:
            self.head = Node([val])
            self.tail = self.head
        elif index > (self.abs_count - 1):
            if self.tail.count == MaxElems:
                threshold = (MaxElems + 1) // 2
                copy = self.tail.array[threshold:]

                self.tail.array[threshold:] = [None for i in range(MaxElems // 2)]
                self.tail.next = Node(copy)
                self.tail.count = threshold

                self.tail = self.tail.next        
                self.tail.array[self.tail.count] = val
                self.tail.count += 1
            else:
                self.tail.array[self.tail.count] = val
                self.tail.count += 1
        else:
            current = self.head

            while (index + 1) > current.count:
                index -= current.count
                current = current.next

            if current.count != MaxElems:
                copy = current.array[index:current.count]
                current.array[index] = val
                current.array[index + 1: current.count + 1] = copy
                current.count += 1
            else:
                self.abs_count += 1

                last = current.array[-1]
                copy = current.array[index:-1]
                current.array[index] = val
                current.array[index + 1:] = copy

                threshold = (MaxElems + 1) // 2
                copy = current.array[threshold:]
                current.next = Node(copy)
                current.next.array[current.next.count] = last
                current.next.count += 1
                current.array[threshold:] = [None for i in range(MaxElems // 2)]
                current.count = threshold

                if current is self.tail:
                    self.tail = current.next
    
        self.abs_count += 1

    def actual_state(self):
        if self.head is None:
            print('Uninitialised list!')
            return 1

        text = ''
        current = self.head
        while current is not None:
            text += str(current.array) + '\n'
            current = current.next

        print(text[:-1])

    def __str__(self):
        if self.head is None:
            return 'Uninitialised list!'

        text ='['
        current = self.head
        while current is not None:
            for i in range(current.count):
                text += f'{current.array[i]}, '
            current = current.next

        return text[:-2] + ']'

    def delete(self, index):
        if self.head is None or (self.abs_count - 1) < index:
            raise IndexError('Index out of bounds!')
        
        current = self.head
        while (index + 1) > current.count:
            index -= current.count
            current = current.next

        threshold = (MaxElems + 1) // 2
        try:
            if (current.count - 1) < threshold and (current.next.count + current.count - 1) <= MaxElems:
                current.array[index:current.count - 1] = current.array[index + 1: current.count]
                current.array[current.count - 1:current.count - 1 + current.next.count] = current.next.array[:current.next.count]
                current.count += current.next.count - 1

                if self.tail is current.next:
                    self.tail = current

                current.next = current.next.next
            else:
                current.array[index:current.count - 1] = current.array[index + 1:current.count]
                current.array[current.count - 1] = None
                current.count -= 1
        except AttributeError:
            current.array[index:current.count - 1] = current.array[index + 1:current.count]
            current.array[current.count - 1] = None
            current.count -= 1

        self.abs_count -= 1     

def main():
    test = UnrolledList()
    for i in range(1, 10):
        test.insert(i)
    print(test.get(4))
    test.insert(10, 1)
    test.insert(11, 8)
    test.actual_state()
    print('-' * 30)
    test.delete(1)
    test.delete(2)
    test.actual_state()

if __name__ == main():
    main()