def palindrome(i):
    e = len(i) - 1
    f = 0
    while (f<e):
        if (i[f] != i[e]):
            return False
        else:
            f += 1
            e -= 1
    return True
    
r = (1, 2, 4, 8, 16, 8, 4, 2, 1)
if (palindrome(r)):
    print('The tuple is flip-flop.')
else:
    print('The tuple is not flip-flop.')
