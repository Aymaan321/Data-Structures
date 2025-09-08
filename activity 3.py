list1 = [4, 6, 2, 8, 9, 1, 5, 3, 7]
print('Original list: ', list1)
count = 0
for i in list1:
    count += i
avg = count / len(list1)
print('Sum: ', count)
print('Average: ', avg)
list1.sort()
print('Smallest element is ', list1[0])
print('Largest element is ', list1[-1])
