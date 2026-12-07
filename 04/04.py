def inst(s: str) -> int:
    #manually ignore the newline if its there
    if s[-1] == '\n':
        l = len(s) - 1
    else:
        l = len(s)

    d = {}    
    for n in range(len(s)):
        if s[n] != '?' and s[n] != '\n':
            if s[n] in d.keys():
                d[s[n]].append(n)
            else:
                d[s[n]] = [n]

    #print(d)
    #trivial case, one or fewer characters can always be done in one instruction
    if len(d.keys()) < 2:
        return 1


    #this bit checks for collisions by comparing the indexes of relevant characters
    #modulo i, if theyre all distinct return 1
    for i in range(len(d.keys()), l):
        t = {}
        coll = False
        for c in d.keys():
            for j in d[c]:
                #print(i, t, c)
                if j%i in t.keys():
                    if t[j%i] != c:
                        #print(i, t, c)
                        coll = True

                else:
                    t[j%i] = c

                if coll:
                    break

            if coll:
                break
        #print(t)

        if not coll:
            return i
    
    return l



if __name__ == "__main__":

    f = open("input.txt")
    d = f.read().replace('\n', "")
    f.close()

    g = open("input2.txt")
    e = g.read().replace('\n', '')
    g.close()

    print("input2.txt", inst(e))
    print("input.txt", inst(d))
    