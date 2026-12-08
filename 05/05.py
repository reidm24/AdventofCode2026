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
    funcs = set()
    funcs.add(lambda x:x)

    for b in bs:
        b = b.strip('[]\n')

        if b == "bksp":
            #print('bksp')
            funcs.add(bksp)
        elif b == "oct":
            funcs.add(octn)
        elif b[0] == '*':
            #print('mult', b[1:])
            funcs.add(lambda x, y=int(b[1:]) : x if x * y > 9999 else x * y)
        elif b[0] == '/':
            #print('div', b[1:])
            funcs.add(lambda x, y=int(b[1:]): x // y)
        elif b.find('-') > 0:
            #print('repl', b[0:b.index('-')], b[b.index('>')+1:])
            funcs.add(lambda x, y=b[0:b.index('-')], z=b[b.index('>')+1:]: repl(x, y, z))
        else:
            #print('append', b)
            funcs.add(lambda x, y=int(b): x if (x * 10) + y > 9999 else (x * 10) + y)

    #print(funcs)

    
    outs = set()
    outs.add(0)
    new_o = set()

    cont = True
    while cont:
        new_o = set()
        for o in outs:
            for f in funcs:
                #print(f, o)
                f(0)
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