ans = (lambda x: x * 4)
def ans(x):
    return x * 4
print(ans(6))

# c = [37.8, 39.2, 41, 43.5, 45.7]
# f = list(map(lambda x : x**4, c))
# print(f)


# map
items = [1,2,3,4,5]
squared = list(map(lambda x: x**2, items))
print(squared)

number_list = [1,2,3,4,5,6,7,8,9]
even_list = list(filter(lambda x: x%2==0, number_list))
print(even_list)


number_lis_one = range(-5,5)
positive_list = list(filter(lambda x: x>=0, number_lis_one))
negative_list = list(filter(lambda x: x<0, number_lis_one))
print(positive_list)
print(negative_list)
