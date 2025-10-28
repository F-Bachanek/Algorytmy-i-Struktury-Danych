class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self): # To samo
        return self.head is None
    
    def length(self): # To samo
        node = self.head
        count = 0

        while node is not None:
            count += 1
            node = node.next
        
        return count

    def get(self): # Podobnie
        try:
            return self.head.data
        except AttributeError:
            return None
    
    def remove_end(self): # Zmienione z użyciem tail
        try:
            (self.tail.prev).next = None
            self.tail = self.tail.prev
        except: # Gdy lista ma jeden element lub 0
            self.head = None
            self.tail = None
            
    def remove(self): # Sprawdzone
        try:
            self.head = self.head.next
            self.head.prev = None
        except AttributeError:
            pass

    def add(self, data): # Przepięcie w rugą stronę
        node = Node(data)

        if self.tail is None: # Gdy lista pusta
            self.tail = node
            self.head = node
        else:
            node.next = self.head
            self.head = node
            node.next.prev = node

    def append(self, data): # Zmienione
        node = Node(data)

        try:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        except:
            self.head = node
            self.tail = node

    def __str__(self): # To samo
        text = ''
        node = self.head

        while node is not None:
            text += str(node.data) + '\n'
            node = node.next

        return text[:-1]
    
    def destroy(self): # Jednokierunkowe usuwanie referencji
        node = self.head

        while node is not None:
            node.prev = None
            node = node.next

        self.head = None
        self.tail = None
        
    def backwards_str(self):
        text = ''
        node = self.tail

        while node is not None:
            text += str(node.data) + '\n'
            node = node.prev

        return text[:-1]



def main():
    #Część testowa
    PW = ('PW', 'Warszawa', 1915)
    UJ = ('UJ', 'Kraków', 1364)
    AGH = ('AGH', "Kraków", 1919)
    UW = ('UW', 'Warszawa', 1915)
    UP = ('UP', 'Poznań', 1919)
    PG = ('PG', 'Gdańsk', 1945)

    uczelnie = DoublyLinkedList()
    uczelnie.append(AGH)
    uczelnie.append(UJ)
    uczelnie.append(PW)
    print(f'Lista uczelni po dodaniu na koniec od tyłu:\n{uczelnie.backwards_str()}')

    uczelnie.add(UW)
    uczelnie.add(UP)
    uczelnie.add(PG)
    print(f'Lista uczelni po dodaniu na początek od tyłu:\n{uczelnie.backwards_str()}')

    print(f'Długość listy: {uczelnie.length()}')

    uczelnie.remove()
    print(f'Lista po usunięciu pierwszego elementu od tyłu:\n{uczelnie.backwards_str()}')

    uczelnie.remove_end()
    print(f'Lista po usunięciu ostatniego elementu od tyłu:\n{uczelnie.backwards_str()}')

    uczelnie.destroy()
    print(f'Czy lista jest pusta po usunięciu: {uczelnie.is_empty()}')

    uczelnie.remove()
    uczelnie.remove_end()
    uczelnie.append(AGH)
    uczelnie.remove_end()
    print(f"Czy lista jest pusta po usunięciu AGH: {uczelnie.is_empty()}")

if __name__ == main():
    main()