def test():
    dict = {"a": 1, "b": 2, "c": 3}
    charlist = list(dict.items())
    charlist.sort(reverse=True, key=None)
    print(charlist)
    return charlist

test()

def charsort():
    dict = count_characters()
    charlist = list(dict.items())
    alphachar = []
    for char in charlist:
        if char[0].isalpha() == True:
            alphachar.append(char)
    alphachar.sort(reverse=True, key=None)
    return alphachar