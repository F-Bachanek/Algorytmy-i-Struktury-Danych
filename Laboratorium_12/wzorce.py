import time 

def naive(S, W):
    count = comparisons = m = 0

    size = len(W)
    diff = len(S) - size + 1

    while m < diff:
        i = 0
        while i < size:
            comparisons += 1
            if W[i] != S[m + i]:
                break
            i += 1 
        else:
            count += 1
        m += 1

    return (count, comparisons)

def hash(word):
    hw = 0
    d, q = 256, 101

    for i in range(len(word)):
        hw = (hw * d + ord(word[i])) % q
    
    return hw

def RabinKarpNonrecursively(S, W):
    count = comparisons = collisions = m = 0
    d, q, h = 256, 101, 1

    size = len(W)
    diff = len(S) - size
    hW = hash(W)
    
    for i in range(size - 1):
        h = (h * d) % q

    while m < diff:
        hS = hash(S[m:m + size])
        if hW == hS:
            i = 0
            while i < size:
                comparisons += 1
                if W[i] != S[m + i]:
                    collisions += 1
                    break
                i += 1
            else:
                count += 1
        m += 1
        comparisons += 1

    return (count, comparisons, collisions)

def RabinKarpRecursivley(S, W):
    count = comparisons = collisions = m = 0
    d, q, h = 256, 101, 1

    size = len(W)
    diff = len(S) - size
    hW = hash(W)
    hS = hash(S[0:size])
    
    for i in range(size - 1):
        h = (h * d) % q

    while m < diff:
        if hW == hS:
            i = 0
            while i < size:
                comparisons += 1
                if W[i] != S[m + i]:
                    collisions += 1
                    break
                i += 1
            else:
                count += 1
        hS = (d * (hS - ord(S[m]) * h) + ord(S[m + size])) % q
        m += 1
        comparisons += 1
        
    if hW == hS:
            i = 0
            while i < size:
                comparisons += 1
                if W[i] != S[m + i]:
                    collisions += 1
                    break
                i += 1
            else:
                count += 1
    comparisons += 1

    return (count, comparisons, collisions)

def kmp_table(W):
    sizeW = len(W)
    T = [-1 for i in range(sizeW + 1)]
    pos = 1
    cnd = 0

    while pos < sizeW:
        if W[pos] == W[cnd]:
            T[pos] = T[cnd]
        else:
            T[pos] = cnd
            while cnd >= 0 and W[pos] != W[cnd]:
                cnd = T[cnd]
        pos += 1
        cnd += 1

    T[-1] = cnd
    return T

def kmp_search(S, W):
    m = i = nP = comparisons = 0
    
    P = []
    T = kmp_table(W)
    sizeS = len(S)
    sizeW = len(W)

    while m < sizeS:
        if W[i] == S[m]:
            m += 1
            i += 1
            if i == sizeW:
                P.append(m - i)
                nP += 1
                i = T[i]
        else:
            i = T[i]
            if i < 0:
                m += 1
                i += 1
        comparisons += 1

    return (nP, P, comparisons, T) 

def main():
    with open('lotr.txt', encoding='utf-8') as f:
        text = f.readlines()
    
    S = " ".join(text).lower()
    W = 'time.'
    
    t_start = time.perf_counter()
    count, comparisons = naive(S, W)
    t_stop = time.perf_counter()
    print(f"{count}; {comparisons}; {t_stop-t_start:.7}")

    t_start = time.perf_counter()
    count, comparisons, collitions = RabinKarpNonrecursively(S, W)
    t_stop = time.perf_counter()
    print(f"{count}; {comparisons}; {collitions}; {t_stop-t_start:.7}")

    t_start = time.perf_counter()
    count, comparisons, collitions = RabinKarpRecursivley(S, W)
    t_stop = time.perf_counter()
    print(f"{count}; {comparisons}; {collitions}; {t_stop-t_start:.7}")

    t_start = time.perf_counter()
    nP, P, comparisons, T = kmp_search(S, W)
    t_stop = time.perf_counter()
    print(f"{nP}; {comparisons}; {T}")

if __name__ == '__main__':
    main()