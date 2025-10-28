def suffix_array(word):
    array = []

    for index in range(len(word)):
        array.append((index, word[index:]))

    array = sorted(array, key=lambda x: x[1])
    return [e[0] for e in array]

def binary_search(text, pattern, suffixes = None):
    if suffixes is None:
        suffixes = suffix_array(text)
    

class Node:
    def __init__(self, word):
        self.word = word
        self.successors = []
    
    def __hash__(self):
        return self.word
    
    def __eq__(self, other):
        try:
            return self.word == other.word
        except AttributeError:
            return self.word == other
        
    def __str__(self):
        return self.word

    def __repr__(self):
        return f"Node({self.word})"

class Trie:
    def __init__(self, source, compressed: bool = True):
        self.root = []
        
        for reverse_iterator in range(1, len(source) + 1):
            current_list = self.root

            for iterator in range(reverse_iterator, 0, -1):
                try:
                    index = current_list.index(source[-iterator])
                    current_list = current_list[index].successors
                except ValueError:
                    N = Node(source[-iterator])
                    current_list.append(N)
                    current_list = N.successors
                    
        if compressed:
            self.root = [self.__compress(node) for node in self.root]

    def __compress(self, node):
        if len(node.successors) == 1:
            new_node = Node(node.word + node.successors[0].word)
            new_node.successors = [self.__compress(N) for N in node.successors[0].successors]
            
            return new_node
        elif len(node.successors) != 0:
            node.successors = [self.__compress(N) for N in node.successors]

            return node
        else:
            return node
        
Test = Trie('banana\0')
print(Test.root)