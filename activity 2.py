def match_words(words):
    count = 0
    list1 = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            count += 1
            list1.append(word)
    print('list of words with first and last character same: \n', list1)
    return count

count1 = match_words(['abc', 'cfc', 'xyz', 'aba', '1221'])
print(count1)
