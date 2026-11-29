# exercise 1
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[:5])
print(numbers[3:7])
print(numbers[::2])
print(numbers[9::-1])
print(numbers[9:6:-1])

# exercise 2
scores = [78, 95, 62, 88, 70, 95]
new_scores_1 = sorted(scores)
new_scores_2 = sorted(scores,reverse=True)
scores.sort
print(scores) # 显示按升序排列的列表
scores.reverse
print(scores) # 显示反转后的列表

# exercise 3
names = ["Tom", "Jack", "Lucy", "Mike"]
scores = [85, 92, 78, 96]
for names in enumerate(names,start=1): # enumerate返回的是一个可迭代对象？还有，enumerate()和zip()的颜色为啥都是绿的，和别的函数不一样
    print(names)
for names,sorces in zip(names,):
    print(names,sorces) #zip还没整明白

# exercise 4 
numbers = list(range(1, 21))

print(list(num**2 for num in numbers))
print(list(num for num in numbers if num % 2 == 0))
print(list(num for num in numbers if num > 10))
print(list(num**2 for num in numbers if num % 2 == 0))

for num in numbers:
    if num % 2 == 0:
        print("奇数")
    else:
        print("偶数")

'''
修改后
names = ['Tom', 'Jack', 'Lucy']
for index, names in enumerate(names,start=1):
    print(index, names)

names = ['Tom', 'Jack']
scores = [80, 90]
for name, score in zip(names, scores):
    print(name,score)

result = [num ** 2 for num in range(20) if num > 10 and num % 2 != 0 ]
'''