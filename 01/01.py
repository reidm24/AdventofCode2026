f = open("input.txt")

ns = {}

for  n in f.readlines():
    if n in ns.keys():
        ns[n] += 1
    else:
        ns[n] = 1

sorted_ns = sorted(ns, key = lambda x: ns[x], reverse=False)

print(sorted_ns[0:3])

print(int(sorted_ns[0]) * int(sorted_ns[1]) * int(sorted_ns[2]))