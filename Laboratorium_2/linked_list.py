class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None
    
    def length(self):
        node = self.head
        count = 0

        while node is not None:
            count += 1
            node = node.next
        
        return count

    def get(self):
        if self.head is None:
            raise BaseException('List is empty')
        return self.head.data
    
    def remove_end(self):
        try:
            node = self.head.next
            previous = node

            while node.next is not None:
                previous = node
                node = node.next

            previous.next = None
        except:
            self.head = None
        
    def remove(self):
        try:
            self.head = self.head.next
        except AttributeError:
            pass

    def add(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node

    def append(self, data):
        node_to_add = Node(data)
        node = self.head

        try:
            while node.next is not None:
                node = node.next
            node.next = node_to_add
        except:
            self.head = node_to_add

    def __str__(self):
        text = ''
        node = self.head

        while node is not None:
            text += str(node.data) + '\n'
            node = node.next

        return text[:-1]
    
    def destroy(self):
        self.head = None

def main():
#Część testowa
    PW = ('PW', 'Warszawa', 1915)
    UJ = ('UJ', 'Kraków', 1364)
    AGH = ('AGH', "Kraków", 1919)
    UW = ('UW', 'Warszawa', 1915)
    UP = ('UP', 'Poznań', 1919)
    PG = ('PG', 'Gdańsk', 1945)

    uczelnie = LinkedList()
    uczelnie.append(AGH)
    uczelnie.append(UJ)
    uczelnie.append(PW)
    print(f'Lista uczelni po dodaniu na koniec:\n{uczelnie}')

    uczelnie.add(UW)
    uczelnie.add(UP)
    uczelnie.add(PG)
    print(f'Lista uczelni po dodaniu na początek:\n{uczelnie}')

    print(f'Długość listy: {uczelnie.length()}')

    uczelnie.remove()
    print(f'Lista po usunięciu pierwszego elementu:\n{uczelnie}')

    uczelnie.remove_end()
    print(f'Lista po usunięciu ostatniego elementu:\n{uczelnie}')

    uczelnie.destroy()
    print(f'Czy lista jest pusta po usunięciu: {uczelnie.is_empty()}')

    uczelnie.remove()
    uczelnie.remove_end()
    uczelnie.append(AGH)
    uczelnie.remove_end()
    print(f"Czy lista jest pusta po usunięciu AGH: {uczelnie.is_empty()}")

if __name__ == main():
    main()