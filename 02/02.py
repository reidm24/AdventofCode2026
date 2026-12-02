def distance(d:str) -> int:
    
    s = "roygbv"
    prev = d[0]
    t = s.index(d[0])
    if t == 0:
        t = 6

    for c in d[1:]:
        if c == prev:
            t += 6
        else:
            t += (s.index(c) - s.index(prev)) % 6
        prev = c

    return t

def distance2(d:str) ->int:
    s = "roygbv"
    s_opt = "rvbgyo"
    #it's more correct to make a counter, but this lets me reuse more code
    e = sorted(d, key=lambda x: s_opt.index(x) )
    prev = e[0]
    t = s.index(e[0])
    if t == 0:
        t = 6
    
    for c in e[1:]:
        if c == prev:
            t += 6
        else:
            t += (s.index(c) - s.index(prev)) % 6
        prev = c
    return t

if __name__ == "__main__":
    print("Part 1")
    f = open("input.txt")
    # it's almost certainly better practice to read smaller increments at a time
    ##  inside of the function but I'm Lazy
    d = f.readline()
    f.close()
    print("input:" + str(distance(d[:-1])))


    print("Part 2:")
    print("input:" + str(distance2(d[:-1])))


