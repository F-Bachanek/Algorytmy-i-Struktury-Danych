import time

with open("lotr.txt", encoding='utf-8') as f:
    text = f.readlines()

S = ' '.join(text).lower()


def hash_word(word, q=101):
    """hash word using binary shift and mod division
    :param word: The word to hash.
    :param q: A prime number
    :return: The hash of the word"""
    hw = 0
    for i in range(len(word)):
        hw = ((hw << 8) + ord(word[i])) % q

    return hw


q = 101


def rabin_polykarp(S: str, Ws: list[str]) -> tuple[list[int], int]:
    """
    Use modified rabin-karp algorithm to find counts and collisions for several substrings of same size.
    :param S: The string to look through.
    :param W: The list of substrings to match. Each element must be the same length.
    :return: Tuple of amount of occurrences, hash comparison counts and collision counts
    """
    # init
    M = len(S)
    N = len(Ws[0])
    N_len = len(Ws)
    counts = [0 for _ in range(N_len)]
    collisions = 0
    hWs = {hash_word(W) for W in Ws}
    hS = hash_word(S[:N])

    # first iter is checked manually
    if hS in hWs:
        for i, W in enumerate(Ws):
            if S[:N] == W:
                counts[i] += 1
            else:
                collisions += 1

    # calculate H
    h = 1
    for i in range(N):
        h = (h << 8) % q

    # starting points
    for m in range(1, M - N + 1):
        # constuct new hash
        hS = (((hS << 8) - ord(S[m - 1]) * h) + ord(S[m + N - 1])) % q
        if hS < 0:
            hS += q

        # check hashes
        if hS not in hWs:
            continue


        # rule out the same hash for different strings
        for i, W in enumerate(Ws):
            if S[m:m + N] == W:
                counts[i] += 1
                break
        else:
            collisions += 1

    return counts, collisions


def print_res(Ws, counts, collisions):
    word_count = 0
    for i,W in enumerate(Ws):
        if counts[i]:
            word_count +=1


    for w, count in zip(Ws, counts):
        print(f"{w}, {count}")
    print(word_count)
    print(collisions)


if __name__ == "__main__":
    W = ['gandalf', 'looking', 'blocked', 'comment', 'pouring', 'finally', 'hundred', 'hobbits', 'however', 'popular',
         'nothing', 'enjoyed', 'stuffed', 'relaxed', 'himself', 'present', 'deliver', 'welcome', 'baggins', 'further']
    test_number = int(input("Podaj numer testu:\n1.Czasy wyszukiwań\n2.Ilości poszczególnych wzorców\n"))

    if test_number == 1:
        t_start = time.perf_counter()
        rabin_polykarp(S, [W[0]])
        t_stop = time.perf_counter()
        print(f"Czas obliczeń: {t_stop - t_start:.7f}")
        t_start = time.perf_counter()
        rabin_polykarp(S, W)
        t_stop = time.perf_counter()
        print(f"Czas obliczeń: {t_stop - t_start:.7f}")
    elif test_number == 2:
        counts, comparisons = rabin_polykarp(S, W)
        print_res(W, counts, comparisons)
    else:
        raise ValueError(f"Test nr {test_number} nie istnieje")
