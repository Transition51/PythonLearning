# Day 03：Python 元组（Tuple）

> 学习阶段：Python 基础强化训练  
> 学习内容：元组创建、查询、不可变性、常用方法、解包  
> 学习时间：约 40 分钟  
> 核心目标：理解元组与列表的区别，能够独立使用元组处理固定结构的数据。

---

## 一、元组的基本概念

元组（Tuple）是 Python 的一种内置数据结构，可以存储多个元素。

基本特性：

1. 有序：元素具有固定的位置，可以使用索引。
2. 不可变：不能对元组中的元素重新赋值。
3. 允许重复：可以存储重复元素。
4. 支持不同数据类型：可以混合存储整数、字符串、布尔值等。

示例：

```python
student = ("Tom", 22, "Computer Science")
```

---

## 二、元组的创建（Create）

### 1. 使用小括号创建

```python
# 空元组
a = ()

# 普通元组
b = (1, 2, 3, 4)

# 混合数据类型
c = ("Tom", 22, True, 3.14)
```

### 2. 单元素元组

特别注意：

```python
a = (5)
b = (5,)

print(type(a))  # int
print(type(b))  # tuple
```

单元素元组必须添加逗号。

### 3. 元组打包

不使用括号也可以创建元组：

```python
student = "Tom", 22, "Computer Science"

print(type(student))  # tuple
```

### 4. tuple() 构造器

```python
a = tuple()

b = tuple([1, 2, 3])

c = tuple("Python")
```

可以将可迭代对象转换成元组。

---

## 三、元组查询（Read）

### 1. 索引

```python
languages = ("Python", "Java", "C++", "Go")

print(languages[0])
print(languages[-1])
```

### 2. 切片

```python
numbers = (0, 1, 2, 3, 4, 5)

print(numbers[1:4])
print(numbers[:3])
print(numbers[::-1])
```

切片遵循左闭右开原则。

### 3. 获取长度

```python
numbers = (10, 20, 30, 40)

print(len(numbers))  # 4
```

### 4. 成员判断

```python
languages = ("Python", "Java", "C++")

print("Python" in languages)      # True
print("PHP" not in languages)     # True
```

### 5. 遍历

```python
languages = ("Python", "Java", "C++")

for language in languages:
    print(language)
```

---

## 四、元组的不可变性

元组创建后，不能修改已有元素。

```python
student = ("Tom", 22, "Computer Science")

student[0] = "Jack"  # TypeError
```

元组没有 append()、insert()、remove() 等列表修改方法。

```python
student.append("Male")  # AttributeError
```

可以使用 del 删除整个变量：

```python
del student
```

注意：删除变量不等于修改元组中的元素。

### 不可变性的补充

如果元组中包含列表，列表内部仍然可以修改：

```python
data = (1, [2, 3], 4)

data[1].append(5)

print(data)
# (1, [2, 3, 5], 4)
```

原因：元组中的列表对象本身是可变的。

---

## 五、元组常用方法

元组常用方法主要有两个。

### 1. count()

统计指定元素出现的次数。

```python
numbers = (1, 2, 3, 2, 4, 2)

print(numbers.count(2))  # 3
```

### 2. index()

获取指定元素第一次出现的位置。

```python
languages = ("Python", "Java", "C++", "Java")

print(languages.index("Java"))  # 1
```

如果元素不存在，会产生 ValueError。

---

## 六、元组解包（Unpacking）

### 1. 基本解包

```python
student = ("Tom", 22, "Computer Science")

name, age, major = student

print(name)
print(age)
print(major)
```

将元组中的元素分别赋值给对应变量。

注意：变量数量通常需要与元组元素数量对应。

### 2. 交换变量

```python
a = 100
b = 200

a, b = b, a

print(a, b)
# 200 100
```

这是 Python 中非常常见的变量交换写法。

### 3. 星号解包

```python
numbers = (1, 2, 3, 4, 5, 6)

first, *middle, last = numbers

print(first)   # 1
print(middle)  # [2, 3, 4, 5]
print(last)    # 6
```

注意：星号接收的部分会形成列表。

---

## 七、列表和元组的区别

| 对比 | List | Tuple |
|---|---|---|
| 创建方式 | [] | () |
| 有序 | 是 | 是 |
| 允许重复 | 是 | 是 |
| 可变 | 是 | 否 |
| 支持索引 | 是 | 是 |
| 支持切片 | 是 | 是 |
| 支持遍历 | 是 | 是 |
| count() | 支持 | 支持 |
| index() | 支持 | 支持 |
| append() | 支持 | 不支持 |
| remove() | 支持 | 不支持 |

使用场景：

- 列表：适合需要频繁增删改的数据。
- 元组：适合固定结构、不希望重新赋值的数据。

例如：
- 列表：购物车、学生成绩集合。
- 元组：坐标、RGB 颜色值、固定记录。

---

## 八、Day 3 练习与复盘

### 练习一：元组创建与查询

完成：
- 创建学生信息元组。
- 索引查询姓名和年龄。
- 使用切片获取专业和学校。
- 获取元组长度。
- 使用 in 判断元素是否存在。

发现的问题：

最初使用 `info[2:3]`，只获取了一个元素。

正确写法：

```python
info[2:4]
```

复盘：切片的 stop 不包含在结果中。

### 练习二：元组不可变性

完成：
- 创建元组。
- 观察索引赋值错误。
- 观察 append() 调用错误。
- 使用 count() 和 index()。

结果：正确。

### 练习三：元组解包

完成：
- 基本元组解包。
- 使用解包交换两个变量。
- 使用星号解包提取中间元素。

结果：全部正确。

---

## 九、Day 3 第一部分验收

- [x] 理解元组的基本特性。
- [x] 掌握元组创建。
- [x] 掌握索引和切片。
- [x] 掌握 len()、in。
- [x] 掌握 count()、index()。
- [x] 理解元组不可变性。
- [x] 掌握基本解包和星号解包。

### 需要继续加强

1. 切片的起止索引。
2. Python 变量命名规范。

### 下一部分

字符串（String）：

- 字符串创建。
- 索引与切片。
- 字符串不可变性。
- 常用字符串方法。
- 查找、替换、分割、拼接。
- 字符串格式化。
- 文本处理实战。

