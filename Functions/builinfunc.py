A = [12,4,56,7,8,9]
# print(sorted(A))
B=[False,False,False,False]
# print(any(B))
# print(all(B))

groceries = ['bread', 'milk', 'butter']
# print(enumerate(groceries))

# print(list(enumerate(groceries)))  # [(0, 'bread'), (1, 'milk'), (2, 'butter')]

# print(type(enumerate(groceries)))  # <class 'enumerate'>

enumgrocerries = enumerate(groceries, 10)
# print(list(enumgrocerries))  # [(10, 'bread'), (11, 'milk'), (12, 'butter')]