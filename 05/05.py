def bksp(n:int)->int:
    return n//10

def octn(n:int) -> int:
    if int(oct(n)[2:]) > 9999:
        return n
    else:
        return int(oct(n)[2:])

def repl(n:int, a:str, b:str) ->int:
    return int(str(n).replace(a, b))

def outputs(buttons:str) -> int:
    bs = buttons.split(' ')
    #set of functions contructed based on buttons
    # the identity function was added to simplify later steps
    funcs = set()
    funcs.add(lambda x:x)

    for b in bs:
        b = b.strip('[]\n')

        if b == "bksp":
            funcs.add(bksp)
        elif b == "oct":
            funcs.add(octn)
        elif b[0] == '*':
            funcs.add(lambda x, y=int(b[1:]) : x if x * y > 9999 else x * y)
        elif b[0] == '/':
            funcs.add(lambda x, y=int(b[1:]): x // y)
        elif b.find('-') > 0:
            funcs.add(lambda x, y=b[0:b.index('-')], z=b[b.index('>')+1:]: repl(x, y, z))
        else:
            funcs.add(lambda x, y=int(b): x if (x * 10) + y > 9999 else (x * 10) + y)

    
    outs = set()
    outs.add(0)

    #map the set of outputs to each function and repeat until it stops giving new outputs 
    # making this a for loop solves part 1 
    cont = True
    while cont:
        new_o = set()
        for o in outs:
            for f in funcs:
                new_o.add(f(o))

        if outs == new_o:
            cont = False

        outs = new_o

    return sum(outs)

if __name__ == "__main__":
    f = open("input.txt")
    e = f.readline()
    r = f.readline()
    f.close()

    print("example", outputs(e))
    print("real", outputs(r))