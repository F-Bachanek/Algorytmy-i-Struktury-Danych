class Node:
    def __init__(self, string):
        self.string = string
        self.children = {}
        
class Trie:
    def __init__(self, string):
        self.root = Node(None)
        for i in range(len(string)):
            suf = string[i:]
            self.decompose(suf, self.root)
        self.connect(self.root, None)
        
    def decompose(self, suf, node):
        if len(suf) == 0:
            return
        l = suf[0]
        if l not in node.children.keys():
            node.children[l] = Node(l)
        self.decompose(suf[1:], node.children[l])
        
    def connect(self, node, prev):
        if len(node.children) == 1:
            del prev.children[node.string]
            new_str = node.string
            while len(node.children) == 1:
                s = list(node.children.keys())[0]
                node = node.children[s]
                new_str += s
            node.string = new_str
            prev.children[new_str] = node
        if len(node.children) > 0:
            static_d = list(node.children.values())
            for l in static_d:
                self.connect(l, node)
        return
    
    def search(self, key):
        return self.rek_search(self.root, key, 0)
    
    def rek_search(self, node, key, f_count):
        for s, chl in node.children.items():
            if len(key) > len(s):
                if key[:len(s)] == s:
                    f_count = self.rek_search(chl, key[len(s):], f_count)
                else:
                    continue
            else:
                if key == s[:len(key)]:
                    f_count += self.count_leaves(chl, 0)
        return f_count
        
    def count_leaves(self, node, num):
        for chl in node.children.values():
            num = self.count_leaves(chl, num)
        if len(node.children.values()) == 0:
            num += 1
        return num
        
    def print_tree(self):
        print("==============")
        self._print_tree(self.root, 0)
        print("==============")

    def _print_tree(self, node, lvl):
        N = len(node.children)
        n = len(node.string) if node.string is not None else 4
        if N > 0:
            lis = list(node.children.values())
            for i in range(N//2):
                self._print_tree(lis[i], lvl+n)
            print(lvl*' ', node.string)
            for i in range(N//2, N):
                self._print_tree(lis[i], lvl+n)
        else:
            print(lvl*' ', '0' if node.string == '\0' else node.string)
            
T = Trie('banana\0')
print('Drzewo sufiksowe:')
T.print_tree()
print('\nWyszukiwanie ilości powtórzeń wzorca:')
for elem in ['nan', 'bana', 'na', 'mango', 'a']:
    print(f'{elem}: {T.search(elem)}')


# tablice sufiksowe

def bin_find(string, tab, word):
    N = len(string)
    w = len(word)
    lb = 0
    ub = N
    while True:
        m = (ub + lb) // 2
        if m == lb:
            idx = tab[lb]
            if string[idx:idx+w] == word:
                return True
            return False
        idx = tab[m]
        if string[idx:idx+w] == word:
            return True
        elif string[idx:idx+w] < word:
            lb = m
        else:
            ub = m

string = 'banana\0'
tab = []
for i in range(len(string)):
    suf = string[i:]
    tab.append((i, suf))
tab.sort(key=lambda x: x[1])
tab = [x[0] for x in tab]
print('\n\nTablica sufiksowa:')
print(tab)
print('\nZnajdywanie wzorca:')
for elem in ['nan', 'banna', 'na', 'mango', 'z', 'nana', 'a']:
    print(f'{elem}: {bin_find(string, tab, elem)}')