def countsquares(s:list[str], i:int, j:int) -> int:
    t = 0
    for k in range(1, min(len(s) - i, len(s) - j)):
        if s[i][j+k] == s[i+k][j] == s[i+k][j+k] == '#':
            t += 1
    return t

def countdiagonal(s:list[str], i:int, j:int) -> int:
    t = 0
    for k in range(1):
        pass
    return t


def squares(s: list[str]) -> int:
    t = 0

    for i in range(len(s)):
        for j in range(len(s[0])):
            if s[i][j] == '#':
                t += countsquares(s, i, j)
    
    return t


if __name__ == "__main__":
    

    f = open("input.txt")
    d = f.readlines()
    f.close()
    print("input:" + str(squares(d)))


    print("Part 2:")
    print("input:" + str())