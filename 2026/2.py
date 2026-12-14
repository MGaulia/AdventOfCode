from collections import Counter

cost = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def get_cost(start, finish):
    if start == finish:
        return 6
    if cost[finish] < cost[start]:
        return 6 - (cost[start] - cost[finish])
    return cost[finish] - cost[start]

path = [i for i in open("data/2.txt").read()][:-1]
index, letter = 0, 'r'

total = 0
for i in path:
    next = i
    total += get_cost(letter, next)
    letter = next

print("Part 1: ", total)

def apply_best_move(start, freq):
    maxdistance = 0
    maxletter = None
    for k in freq:
        currdistance = get_cost(start, k)
        if currdistance > maxdistance:
            maxdistance = currdistance
            maxletter = k

    freq[maxletter] -= 1
    if freq[maxletter] == 0:
        del freq[maxletter]

    return get_cost(start, maxletter), maxletter

freq = Counter(path)
letter = 'r'
total = 0
while freq:
    moved, nextletter = apply_best_move(letter, freq)
    total += moved
    letter = nextletter

print("Part 2: ", total)
