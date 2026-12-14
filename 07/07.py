ri = {}

def res_inst(s:str) -> tuple[int, int]:
    if not isinstance(ri[s], tuple):
        l = ri[s]
        t = res_inst(l[0])
        if type(l[1]) is tuple:
            ri[s] = (t[0]+l[1][0], t[1]+l[1][1])
        else:
            t2 = res_inst(l[-1])
            ri[s] = ((t[0]+t2[0])/2, (t[1]+t2[1])/2)


    return ri[s]
    

if __name__ == "__main__":

    fr = open("input.txt")
    r = fr.readlines()
    fr.close()

    
    #part 1
    for i in r:
        w = i.strip().split(" ")
        if "at" in i:
            ri[w[0]] = tuple([int(a) for a in w[-1].split(",")])

        elif "from" in i:
            ri[w[0]] = [w[-1],  tuple([int(a) for a in w[-3].split(",")])]

        else:
            ri[w[0]] = [w[-1], w[-3]]

    print("SHOVEL", res_inst("SHOVEL"))

    #TODO part 2