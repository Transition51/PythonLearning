# 基础CRUD
fruits = ["apple","banana","orange"]

fruits.append("西瓜")
fruits.insert(1,"grape")
fruits[0]="strawberry"
print(fruits)
print(len(fruits))

# 成绩管理
scores = [78,85,92,66,88]
scores[3] = 75
scores.append(95)
scores.remove(85)
removed_score = scores.pop(-1)
print(scores)
print(removed_score)

# 购物车管理
cart = []
cart.extend(['apple','milk','toast']) #习惯上是使用双引号还是单引号呢
cart.insert(1,'egg')
cart.remove('toast')
removed_cart = cart.pop(0)
print(cart)
print(removed_cart)

if 'milk' in cart:
    print("Milk is still in the cart.")
