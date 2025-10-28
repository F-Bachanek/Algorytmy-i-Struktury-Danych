class CyclicList:
    def __init__(self):
        self.__list = [None for i in range(5)]
        self.__size = 5
        self.__in = 0
        self.__out = 0

    def is_empty(self):
        return (self.__in == self.__out)
    
    def peek(self):
        return self.__list[self.__out]
    
    def dequeue(self):
        if (self.__out is self.__in):
            return None
        
        temp = self.__list[self.__out]
        self.__list[self.__out] = None
        self.__out = (self.__out + 1) % self.__size 

        return temp

    def enqueue(self, val):
        self.__list[self.__in] = val
        self.__in = (self.__in + 1) % self.__size

        if (self.__out == self.__in):
            temp = self.__list[:]

            self.__list = temp[:self.__in]
            self.__list.extend([None for i in range(self.__size)])
            self.__list.extend(temp[self.__in:])

            self.__out += self.__size
            self.__size *= 2

    def __str__(self):
        if (self.__out is self.__in):
            return '[]'
                
        it1 = self.__in
        it2 = self.__out
        size = self.__size

        text = '['
        while it2 != it1:
            text += f'{self.__list[it2]}, '
            it2 = (it2 + 1) % size

        return (text[:-2] + ']')
        
    def actual_state(self):
        print(str(self.__list))
    
def main():
    TestList = CyclicList()
    for i in range(1,5):
        TestList.enqueue(i)

    test = TestList.dequeue()

    print(test)
    print(TestList.peek())
    print(TestList)

    for i in range(5, 9):
        TestList.enqueue(i)

    TestList.actual_state()

    while True:
        test = TestList.dequeue()
        if test is None:
            break
        print(test)

    print(TestList)

if __name__ == main():
    main()