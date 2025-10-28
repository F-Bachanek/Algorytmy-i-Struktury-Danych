class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val

    def __str__(self):
        return f'{self.key}:{self.val}'

class HashTable:
    def __init__(self, size, c1 = 1, c2 = 0):
        self.__tab = [None for i in range(size)]
        self.__c1 = c1
        self.__c2 = c2
        self.__size = size
    
    def hash(self, key):
        if type(key) == str:
            key = sum([ord(i) for i in key])
        return key % self.__size

    def search(self, key):
        index = self.hash(key)
        
        for i in range(self.__size):
            prospect = (index + self.__c1 * i + self.__c2 * i ** 2) % self.__size
            try:
                if self.__tab[prospect].key == key:
                    return self.__tab[prospect].val
            except AttributeError:
                pass  

    def insert(self, key, val):
        elem = Node(key, val)
        index = self.hash(elem.key)

        first = None
        for i in range(self.__size):
            prospect = (index + self.__c1 * i + self.__c2 * i ** 2) % self.__size
            try:
                if self.__tab[prospect].key == elem.key:
                    self.__tab[prospect] = elem
                    return None
            except AttributeError:
                if first is None:
                    first = prospect
        
        if first is not None:
            self.__tab[first] = Node(key, val)
            return None
             
        raise BaseException('Brak miejsca')
    
    def remove(self, key):
        index = self.hash(key)
        
        for i in range(self.__size):
            prospect = (index + self.__c1 * i + self.__c2 * i ** 2) % self.__size
            try:
                if self.__tab[prospect].key == key:
                    self.__tab[prospect] = None
                    return None
            except AttributeError:
                pass
        
        raise BaseException('Brak danej')

    def __str__(self):
        text = '{'

        for i in range(self.__size):
            text += str(self.__tab[i]) + ', '

        return text[:-2] + "}"


def test1(size, c1 = 1, c2 = 0):
    test_list = HashTable(size, c1, c2)

    keys = [i for i in range(1, 16)]
    keys[5: 7] = [18, 31]
    values = [chr(i).upper() for i in range(ord('a'), ord('a') + 15)]
    
    for i in range(15):
        try:
            test_list.insert(keys[i], values[i])
        except BaseException as msg:
            print(msg)
              
    print(test_list)

    try:
        print(test_list.search(5))
    except BaseException as msg:
        print(msg)

    try:
        print(test_list.search(14))
    except BaseException as msg:
        print(msg)    

    test_list.insert(5, 'Z')
    print(test_list.search(5))
    
    try:
        test_list.remove(5)
    except BaseException as msg:
        print(msg)

    print(test_list)
    print(test_list.search(31))

    try:
        test_list.insert('test', 'W')
    except BaseException as msg:
        print(msg)

    print(test_list)

def test2(size, c1 = 1, c2 = 0):
    test_list = HashTable(size, c1, c2)

    keys = [13 * i for i in range(1, 16)]
    values = [chr(i).upper() for i in range(ord('a'), ord('a') + 15)]

    for i in range(15):
        try:
            test_list.insert(keys[i], values[i])
        except BaseException as msg:
            print(msg)

    print(test_list)

def main():
    #print('Test pierwszy:')
    test1(13)
    #print('Test drugi:')
    test2(13)
    #print('Test drugi, próbkowanie kwadratowe:')
    test2(13, 0, 1)
    #print('Test pierwszy, próbkowanie kwadratowe:')
    test1(13, 0, 1)

if __name__ == main():
    main()