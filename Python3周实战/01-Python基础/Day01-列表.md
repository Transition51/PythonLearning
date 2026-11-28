# Day 01：Python 列表（List）基础 CRUD

> 学习阶段：Python 基础强化训练  
> 学习内容：列表的创建、查询、增加、修改、删除  
> 核心目标：能够独立使用列表完成基本的数据管理操作。

---

## 一、列表的基本概念

### 1. 什么是列表？

列表（List）是 Python 中的一种内置数据结构，可以将多个数据存储在一个容器中。

```python
students = ["Tom", "Jack", "Lucy"]
```

列表具有三个基本特性：

1. **有序性**：元素有固定的位置，可以通过索引访问。
2. **可变性**：创建之后，可以增加、删除、修改元素。
3. **允许重复**：列表中可以存在多个相同的元素。

### 2. 创建列表

**方式一：使用中括号**

```python
# 创建空列表
numbers = []

# 创建包含元素的列表
numbers = [1, 2, 3, 4, 5]

# 不同数据类型可以混合存储
data = [1, "Tom", True, 3.14]
```

**方式二：使用 list() 构造器**

```python
# 创建空列表
a = list()

# 将字符串转换为列表
b = list("Python")

# 将 range 对象转换为列表
c = list(range(5))
```

注意：
- `[]` 是最常见的列表创建方式。
- `list()` 可以创建空列表，也可以将可迭代对象转换为列表。

---

## 二、列表的查询（Read）

### 1. 索引（Index）

列表的索引从 0 开始。

```python
languages = ["Python", "Java", "C++", "Go"]

print(languages[0])  # Python
print(languages[1])  # Java
print(languages[2])  # C++
```

**正向索引：**

从左向右，0、1、2、3……

**负向索引：**

从右向左，-1、-2、-3、-4……

```python
print(languages[-1])  # Go
print(languages[-2])  # C++
```

注意：访问不存在的索引会产生 `IndexError`。

### 2. len()：获取列表长度

`len()` 是 Python 内置函数，用于获取容器中元素的数量。

```python
numbers = [1, 2, 3, 4, 5]

print(len(numbers))  # 5
```

### 3. in 和 not in：成员判断

判断指定元素是否存在于列表中，返回布尔值。

```python
languages = ["Python", "Java", "C++"]

print("Python" in languages)      # True
print("PHP" in languages)         # False
print("PHP" not in languages)     # True
```

### 4. 遍历列表

**方式一：直接遍历元素（推荐）**

```python
languages = ["Python", "Java", "C