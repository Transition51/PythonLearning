
# Exercise 1: List CRUD

fruits = ["apple", "banana", "orange"]

fruits.append("西瓜")
fruits.insert(1, "grape")
fruits[0] = "strawberry"
fruits.remove("banana")

print(fruits)
print(len(fruits))


# Exercise 2: Score Management

scores = [78, 85, 92, 66, 88]

scores[3] = 75
scores.append(95)
scores.remove(85)

removed_score = scores.pop()

print(scores)
print(removed_score)


# Exercise 3: Shopping Cart

cart = []

cart.extend(["apple", "milk", "toast"])
cart.insert(1, "egg")
cart.remove("toast")

removed_item = cart.pop(0)

print(cart)
print(removed_item)

if "milk" in cart:
    print("Milk is still in the cart.")
