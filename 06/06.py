def buildGraph(g:list[str]):
    # build graph as a set of edges and a set of vertices
    # edges are tuples (v1, v2) where v1 < v2
    v = set()
    e = set()

    for l in g:
        l = l.strip().split('-')
        l0 = int(l[0])
        v.add(l0)
        for n in l[1].split(','):
            n = int(n)
            v.add(n)
            m = min(n, l0) 
            h = max(n, l0)
            e.add((m, h))  

    return v, e

#part 1
def center(g: list[str]) -> int:
    # build graph as a set of edges and a set of vertices
    # edges are tuples (v1, v2) where v1 < v2
    v, e = buildGraph(g)

    for l in g:
        l = l.strip().split('-')
        l0 = int(l[0])
        v.add(l0)
        for n in l[1].split(','):
            n = int(n)
            v.add(n)
            m = min(n, l0) 
            h = max(n, l0)
            e.add((m, h))
    
    #remove outer layers until theres none left  
    while len(v) > 1:
        # remove corner and side vertices, theyll have less than 4 edges
        v = set(filter(lambda x: len(list(filter(lambda y: x in y, e))) > 3, v))
        # remove edges that don't ahve both vertices in v
        e = set(filter(lambda x: x[1] in v and x[0] in v, e))

    #since theres only 1 element left pop will be consistent
    return v.pop()

#approach so sketchy idek how to name it yet
def part2():
    #from part 1 we know that 1347 is the center of the grid
    # and that the whole grid is 41x41 elements
    pass


if __name__ == "__main__":

    fe = open("input2.txt")
    e = fe.readlines()
    fe.close()

    fr = open("input.txt")
    r = fr.readlines()
    fr.close()

    #Part 1
    print("example", center(e))
    print("real", center(r))
