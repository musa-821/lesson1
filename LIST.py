shopping_bag=["apple", "banana", "orange"]
print(len(shopping_bag))
shopping_bag.append("grape")
shopping_bag[0]="musa"
shopping_bag.insert(1, "pineapple")
shopping_bag.remove("banana")
shopping_bag.sort()
shopping_bag.reverse()
shopping_bag.extend(["kiwi", "mango"])
shopping_bag.pop()
shopping_bag.copy()
print(shopping_bag.count("mango"))
print(shopping_bag)

full_name="musa hussein"
print(full_name.capitalize())
print(full_name.count("1"))
print(full_name.title())
print(full_name.upper())
print(full_name.lower())
print(full_name.center(20))
print(full_name.replace("hussein","kushow"))
print(full_name.endswith("n"))
print(full_name.split("_"))
print(full_name[1:5]) #slicing