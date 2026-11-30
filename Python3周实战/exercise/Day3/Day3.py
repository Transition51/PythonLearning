# exercise 1 元组创建与查询
# 使用小括号创建元组
info = ("Tom",23,"Computer Science","University A")
# 打印姓名
print(info[0])
# 打印年龄
print(info[1])
# 使用切片获取专业和学校
print(info[2:3])
# 使用 len() 获取元组长度
print(len(info))
# 判断 "Tom" 是否在元组中
if "Tom" in info:
    print("'Tom' is in the tuple")
else:
    print("'Tom' is not in the tuple")


# exercise 2
# 创建元组
Tuple = 1,2,3,4,5
print(type(Tuple))

# 尝试修改元素
# Tuple[1] = 1
# 用append()增加元素
# Tuple.append(2)

# 用count()统计次数
print(Tuple.count(2))
# 用index()查询
print(Tuple.index(5))


# exercise 3
student = ("Jack", 21, "Economics")
# 将元组解包到三个变量中
name, age, speciality = student
# 分别打印三个变量
print(name, age, speciality)
# 创建两个变量 a = 100、b = 200
a = 100
b = 200
# 使用元组解包交换两个变量的值
a, b = b, a
print(a, b)
# 创建一个包含 6 个数字的元组，使用带星号的解包方式，分别获取第一个元素、中间元素和最后一个元素
numbers = 1,2,3,4,5,6
first, *middle, last = numbers
print(first, middle, last)

'''
readme:
- 报错地方已经用#注释掉
'''