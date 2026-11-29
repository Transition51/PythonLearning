# Day 02：Python 列表进阶（List Advanced）

> 学习阶段：Python 基础强化训练  
> 学习目标：掌握列表切片、排序、反转、遍历工具和列表推导式。  
> 核心要求：能够独立使用这些操作处理列表数据。

---

## 一、列表切片（Slicing）

### 1. 基本概念

切片是从一个序列中截取部分元素，形成一个新序列的操作。

基本语法：

```python
list[start:stop:step]
```

三个参数：

| 参数 | 含义 |
|---|---|
| start | 开始索引，包含该位置 |
| stop | 结束索引，不包含该位置 |
| step | 步长，表示每次移动几个位置 |

切片遵循左闭右开原则：

\[
[start, stop)
\]

例如：

```python
numbers = [0, 1, 2, 3, 4, 5]

print(numbers[1:4])
```

结果：

```text
[1, 2, 3]
```

提取索引 1、2、3，不包含索引 4。

### 2. 省略参数

```python
numbers = [0, 1, 2, 3, 4, 5]

print(numbers[:3])   # [0, 1, 2]
print(numbers[2:])   # [2, 3, 4, 5]
print(numbers[:])    # [0, 1, 2, 3, 4, 5]
```

含义：

- `[:n]`：从开头截取前 n 个元素。
- `[n:]`：从索引 n 截取到末尾。
- `[:]`：复制整个列表，产生一个浅拷贝。

注意：`numbers[:]` 得到的是新列表，不是原列表本身。

### 3. 使用 step 指定步长

```python
numbers = list(range(10))

print(numbers[::2])
print(numbers[::3])
print(numbers[1:8:2])
```

结果：

```text
[0, 2, 4, 6, 8]
[0, 3, 6, 9]
[1, 3, 5, 7]
```

### 4. 负向切片

step 为负数时，表示从右向左截取。

```python
numbers = [0, 1, 2, 3, 4, 5]

print(numbers[::-1])
# [5, 4, 3, 2, 1, 0]

print(numbers[4:1:-1])
# [4, 3, 2]
```

也可以使用负索引：

```python
numbers = [0, 1, 2, 3, 4, 5]

print(numbers[-1:-4:-1])
# [5, 4, 3]
```

注意：

- `numbers[::-1]` 可以快速反转列表内容。
- 反向切片时，起始位置应位于结束位置的右侧。
- step 不能为 0。

### 5. 切片速查表

| 表达式 | 含义 |
|---|---|
| `a[1:4]` | 获取索引 1～3 |
| `a[:3]` | 获取前 3 个元素 |
| `a[2:]` | 从索引 2 获取到末尾 |
| `a[:]` | 浅拷贝整个列表 |
| `a[::2]` | 每隔一个元素取值 |
| `a[::-1]` | 反向截取整个列表 |
| `a[-1:-4:-1]` | 获取最后 3 个元素并反向排列 |

---

## 二、列表排序（Sorting）

Python 主要有两种常用排序方式：

- `sort()`
- `sorted()`

### 1. sort()：直接修改原列表

语法：

```python
list.sort()
```

示例：

```python
scores = [78, 95, 62, 88, 70]

scores.sort()

print(scores)
# [62, 70, 78, 88, 95]
```

默认升序排列。

降序排列：

```python
scores = [78, 95, 62, 88, 70]

scores.sort(reverse=True)

print(scores)
# [95, 88, 78, 70, 62]
```

注意：`sort()` 会修改原列表，返回值为 `None`。

### 2. sorted()：返回新的排序列表

```python
scores = [78, 95, 62, 88, 70]

new_scores = sorted(scores)

print(new_scores)
# [62, 70, 78, 88, 95]

print(scores)
# [78, 95, 62, 88, 70]
```

降序：

```python
new_scores = sorted(scores, reverse=True)
```

`sorted()` 不会修改原列表，而是返回新的排序结果。

### 3. 使用 key 自定义排序规则

```python
names = ["Tom", "Alexander", "Jack", "Lucy"]

result = sorted(names, key=len)

print(result)
# ['Tom', 'Jack', 'Lucy', 'Alexander']
```

这里的 `key=len` 表示按照字符串长度进行排序。

### 4. sort() 与 sorted() 对比

| 对比 | sort() | sorted() |
|---|---|---|
| 类型 | 列表方法 | 内置函数 |
| 是否修改原列表 | 是 | 否 |
| 返回值 | None | 新列表 |
| 是否支持降序 | 支持 | 支持 |
| 能否直接处理元组 | 不支持 | 支持 |

---

## 三、列表反转（Reverse）

排序和反转是两个不同的概念。

排序是按照大小或指定规则重新排列。

反转只是将原来的顺序倒过来。

### 1. reverse()：原地反转

```python
numbers = [1, 3, 2, 5, 4]

numbers.reverse()

print(numbers)
# [4, 5, 2, 3, 1]
```

它会直接修改原列表，返回 None。

### 2. reversed()：返回反向迭代器

```python
numbers = [1, 3, 2, 5, 4]

result = reversed(numbers)

print(list(result))
# [4, 5, 2, 3, 1]

print(numbers)
# [1, 3, 2, 5, 4]
```

`reversed()` 不修改原列表，而是返回一个反向迭代器。

### 3. 四种操作对比

| 方法 | 功能 | 修改原列表 |
|---|---|---|
| sort() | 原地排序 | 是 |
| sorted() | 返回排序后的新列表 | 否 |
| reverse() | 原地反转 | 是 |
| reversed() | 返回反向迭代器 | 否 |

---

## 四、enumerate()：同时获取索引和值

### 1. 为什么需要 enumerate()？

普通遍历：

```python
languages = ["Python", "Java", "C++"]

for language in languages:
    print(language)
```

如果希望同时获取索引和值，可以使用：

```python
for i in range(len(languages)):
    print(i, languages[i])
```

但 Python 提供了更简洁的方式：`enumerate()`。

### 2. 基本语法

```python
enumerate(iterable, start=0)
```

参数：

- iterable：需要遍历的可迭代对象。
- start：索引起始值，默认是 0。

示例：

```python
languages = ["Python", "Java", "C++"]

for index, language in enumerate(languages):
    print(index, language)
```

结果：

```text
0 Python
1 Java
2 C++
```

索引从 1 开始：

```python
for index, language in enumerate(languages, start=1):
    print(index, language)
```

结果：

```text
1 Python
2 Java
3 C++
```

### 3. enumerate() 返回什么？

它返回一个 enumerate 迭代器对象，而不是列表。

```python
names = ["Tom", "Jack", "Lucy"]

result = enumerate(names, start=1)

print(list(result))
```

结果：

```text
[(1, 'Tom'), (2, 'Jack'), (3, 'Lucy')]
```

每次迭代会产生一个包含索引和元素的二元组。

可以通过两个变量接收这两个值：

```python
for index, name in enumerate(names, start=1):
    print(index, name)
```

这里涉及一个重要概念：**解包（Unpacking）**。

### 4. 变量命名注意事项

不推荐：

```python
names = ["Tom", "Jack", "Lucy"]

for index, names in enumerate(names, start=1):
    print(index, names)
```

因为循环变量 `names` 会覆盖原来的列表变量。

推荐：

```python
names = ["Tom", "Jack", "Lucy"]

for index, name in enumerate(names, start=1):
    print(index, name)
```

建议：

- `names`：多个姓名。
- `name`：一个姓名。
- `index`：索引或序号。

---

## 五、zip()：同时遍历多个可迭代对象

### 1. 基本用途

假设有两个列表：

```python
names = ["Tom", "Jack", "Lucy"]
scores = [85, 92, 78]
```

希望将姓名和成绩一一对应，可以使用 `zip()`。

### 2. 基本语法

```python
zip(iterable1, iterable2, ...)
```

示例：

```python
names = ["Tom", "Jack", "Lucy"]
scores = [85, 92, 78]

for name, score in zip(names, scores):
    print(name, score)
```

结果：

```text
Tom 85
Jack 92
Lucy 78
```

### 3. zip() 的内部结果

```python
names = ["Tom", "Jack"]
scores = [80, 90]

result = zip(names, scores)

print(list(result))
```

结果：

```text
[('Tom', 80), ('Jack', 90)]
```

zip() 将相同位置的元素组合成元组。

### 4. 同时组合三个列表

```python
names = ["Tom", "Jack", "Lucy"]
scores = [85, 92, 78]
ages = [20, 21, 22]

for name, score, age in zip(names, scores, ages):
    print(name, score, age)
```

### 5. zip() 长度问题

假设两个列表长度不同：

```python
names = ["Tom", "Jack", "Lucy"]
scores = [85, 92]
```

执行：

```python
print(list(zip(names, scores)))
```

结果：

```text
[('Tom', 85), ('Jack', 92)]
```

默认情况下，zip() 会在最短的可迭代对象耗尽时停止。

因此，Lucy 没有被组合进去。

---

## 六、列表推导式（List Comprehension）

### 1. 为什么需要列表推导式？

假设希望将一个列表中的每个元素都乘以 2。

普通写法：

```python
numbers = [1, 2, 3, 4, 5]

result = []

for num in numbers:
    result.append(num * 2)

print(result)
```

使用列表推导式：

```python
numbers = [1, 2, 3, 4, 5]

result = [num * 2 for num in numbers]

print(result)
```

结果：

```text
[2, 4, 6, 8, 10]
```

列表推导式可以简洁地遍历数据、执行计算并创建新列表。

### 2. 基本语法

```python
[表达式 for 变量 in 可迭代对象]
```

例如：

```python
numbers = [1, 2, 3, 4, 5]

result = [num ** 2 for num in numbers]
```

执行逻辑：

1. 遍历 numbers。
2. 每次取出一个元素，赋值给 num。
3. 计算 num 的平方。
4. 将结果加入新列表。

### 3. 带条件的列表推导式

例如：只保留偶数。

```python
numbers = [1, 2, 3, 4, 5, 6]

result = [
    num for num in numbers
    if num % 2 == 0
]

print(result)
# [2, 4, 6]
```

基本语法：

```python
[表达式 for 变量 in 可迭代对象 if 条件]
```

只有满足条件的元素才会进入新列表。

### 4. 条件与计算结合

例如：筛选偶数，并计算平方。

```python
numbers = list(range(1, 11))

result = [
    num ** 2 for num in numbers
    if num % 2 == 0
]

print(result)
# [4, 16, 36, 64, 100]
```

### 5. 条件表达式

条件表达式的语法：

```python
结果1 if 条件 else 结果2
```

例如：

```python
num = 10

result = "偶数" if num % 2 == 0 else "奇数"

print(result)
# 偶数
```

也可以放入列表推导式：

```python
numbers = list(range(1, 11))

result = [
    "偶数" if num % 2 == 0 else "奇数"
    for num in numbers
]

print(result)
```

结果：

```text
['奇数', '偶数', '奇数', '偶数', '奇数',
 '偶数', '奇数', '偶数', '奇数', '偶数']
```

### 6. 条件筛选和条件表达式的区别

条件筛选：

```python
[num for num in numbers if num % 2 == 0]
```

作用：决定哪些元素可以进入新列表。

条件表达式：

```python
["偶数" if num % 2 == 0 else "奇数" for num in numbers]
```

作用：决定每个元素应该生成什么结果。

### 7. 列表推导式与生成器表达式

列表推导式：

```python
result = [num ** 2 for num in range(10)]
```

直接创建一个列表。

生成器表达式：

```python
result = (num ** 2 for num in range(10))
```

返回一个生成器，元素按需产生。

生成器转换成列表：

```python
result = list(num ** 2 for num in range(10))
```

注意：这三种写法不是同一种结构。

本阶段重点掌握列表推导式，生成器将在后续课程深入学习。

---

## 七、Day 2 知识点速查表

| 知识点 | 语法 | 作用 |
|---|---|---|
| 切片 | `a[start:stop:step]` | 截取列表 |
| 原地排序 | `a.sort()` | 修改原列表 |
| 新列表排序 | `sorted(a)` | 返回排序结果 |
| 原地反转 | `a.reverse()` | 修改原列表 |
| 反向迭代 | `reversed(a)` | 返回反向迭代器 |
| 索引遍历 | `enumerate(a)` | 同时获取索引和值 |
| 多序列遍历 | `zip(a, b)` | 组合多个序列 |
| 列表推导式 | `[x for x in a]` | 创建新列表 |
| 条件筛选 | `[x for x in a if 条件]` | 筛选元素 |

---

## 八、Day 2 练习与复盘

### 练习一：列表切片

使用：

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

完成：
1. 获取前 5 个元素。
2. 获取索引 3～6。
3. 获取偶数索引位置的元素。
4. 反向截取整个列表。
5. 获取最后 3 个元素并反向排列。

结果：全部正确。

### 练习二：排序与反转

使用：

```python
scores = [78, 95, 62, 88, 70, 95]
```

学习了 sorted()、sort() 和 reverse()。

发现的问题：
- 最初写成 `scores.sort`，遗漏了括号。
- 没有打印 sorted() 返回的结果。

复盘：
- `scores.sort` 是方法引用。
- `scores.sort()` 才是方法调用。
- 需要主动打印或使用变量接收想观察的结果。

### 练习三：enumerate() 和 zip()

掌握了：
- enumerate() 同时获取索引和值。
- zip() 将多个列表按位置组合。
- 两者返回的都是迭代器。
- 循环中可以使用多个变量进行解包。

发现的问题：
- 使用 `names` 作为循环变量，覆盖了原列表。
- zip() 最初遗漏了第二个列表参数。

### 练习四：列表推导式

掌握了：
- 基本列表推导式。
- 条件筛选。
- 条件表达式。
- 生成器表达式与列表推导式的区别。

发现的问题：
- 最初使用生成器表达式加 list()，而不是直接使用列表推导式。
- 筛选大于 10 的奇数时，遗漏了奇数条件。
- 奇偶判断时，最初把输出结果写反。

### 补充练习验收

- [x] enumerate() 独立使用。
- [x] zip() 独立使用。
- [x] 列表推导式独立使用。
- [x] 理解变量覆盖问题。
- [x] 理解 range() 的左闭右开规则。

---

## 九、Day 2 学习总结

### 已掌握
- 列表切片。
- sort() 和 sorted()。
- reverse() 和 reversed()。
- enumerate()。
- zip()。
- 基本列表推导式和条件筛选。

### 需要继续加强
1. 变量命名，避免覆盖原始数据。
2. 迭代器和解包的理解。
3. range() 的起止边界。
4. 列表推导式的独立编写能力。

### 下一课

Day 3：元组（Tuple）

学习目标：
- 理解元组的特点。
- 掌握元组创建、索引、切片和遍历。
- 理解元组的不可变性。
- 掌握元组解包。
- 理解元组与列表的区别。

