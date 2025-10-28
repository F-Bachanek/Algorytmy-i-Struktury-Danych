import time 

def hash(word):
    hw = 0
    d, q = 256, 101

    for i in range(len(word)):
        hw = (hw * d + ord(word[i])) % q
    
    return hw

def RabinKarp(S, W: list):
    count = {}       
    hashes = {}    
    collisions = 0

    for word in W:        
        if (H := hash(word)) not in hashes.keys():
            hashes[H] = [word]
        else:
            hashes[H].append(word)
        count[word] = 0

    d, q, h, m = 256, 101, 1, 0

    size = len(W[0])              
    diff = len(S) - size
    
    hS = hash(S[0:size])
    
    for i in range(size - 1):
        h = (h * d) % q

    while m < diff:
        if hS in hashes.keys():
            for word in hashes[hS]:
                if word == S[m:m + size]:
                    count[word] += 1
                    break
            else:
                collisions += 1
                    
        hS = (d * (hS - ord(S[m]) * h) + ord(S[m + size])) % q 
        m += 1
       
    if hS in hashes.keys():
        for word in hashes[hS]:
            if word == S[m:m + size]:
                count[word] += 1
                break
        else:
            collisions += 1

    return count, collisions

def test1():
    with open('lotr.txt', encoding='utf-8') as f:
        text = f.readlines()
    S = "".join(text).lower()
    W = ['gandalf', 'looking', 'blocked', 'comment', 'pouring', 'finally', 'hundred', 'hobbits', 'however', 'popular', 'nothing', 'enjoyed', 'stuffed', 'relaxed', 'himself', 'present', 'deliver', 'welcome', 'baggins', 'further']

    t_start = time.perf_counter()
    RabinKarp(S, [W[5]])             # Algorytm zakłada, że argument W jest listą, więc należy przekazać w nawiasach kwadratowych
    t_stop = time.perf_counter()
    print(f"{t_stop-t_start:.7f}")

    t_start = time.perf_counter()
    RabinKarp(S, W)
    t_stop = time.perf_counter()
    print(f"{t_stop-t_start:.7f}")

def test2():
    with open('lotr.txt', encoding='utf-8') as f:
        text = f.readlines()
    S = " ".join(text).lower()
    
    W = ['gandalf', 'looking', 'blocked', 'comment', 'pouring', 'finally', 'hundred', 'hobbits', 'however', 'popular', 'nothing', 'enjoyed', 'stuffed', 'relaxed', 'himself', 'present', 'deliver', 'welcome', 'baggins', 'further']

    count, collitions = RabinKarp(S, W)

    for word in W:
        print(f"{word}, {count[word]}")
    print(sum(count.values()))
    print(collitions)

def main():
    test_id = int(input('Podaj nr testu, 1 lub 2: '))

    if test_id == 1:
        test1()
    elif test_id == 2:
        test2()
    else:
        raise ValueError('Zły numer testu! (Może być tylko 1 lub 2)')

if __name__ == '__main__':
    main()