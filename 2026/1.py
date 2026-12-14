d = {}
for i in open("data/1.txt"):
    num = int(i.strip())
    if num in d:
        d[num]+=1
    else:
        d[num] = 1

def get_top_three_producyt_by_frequency(d, ascending=False):
    tempd = list(dict(sorted(d.items(), key=lambda item: item[1], reverse=ascending)).keys())[:3]
    return tempd[0] * tempd[1] * tempd[2]

print("Part 1:", get_top_three_producyt_by_frequency(d, True))
print("Part 2:", get_top_three_producyt_by_frequency(d))
