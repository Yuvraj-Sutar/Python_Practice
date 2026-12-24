# a = 5
# print(type(a))
# a = 5.5
# print(type(a))
# a = "Python"
# print(type(a))

# lst = [1, 2, 3, 4, 5]
# tpl = (1, 2, 3, 4, 5)

# lst[0] = 100
# tpl[0] = 100  # This will raise an error because tuples are immutable

# s = ("Python")
# print(id(s))
# s = s +"3"
# print(id(s))

# d = {1: "one", 1: "ONE", 2: "two"}
# print(d)  # Output: {1: 'ONE', 2: 'two'}

# r = range(5)
# print(r)  # Output: range(0, 5)
# print(list(r))  # Output: [0, 1, 2, 3, 4]4

# b = bytearray([65, 66, 67])
# b[0] = 97
# print(b)
#   # Output: b'ABC'
 




from sqlalchemy import false


x= None

print(type(x))  # Output: <class 'NoneType'>
print(x == false)  # Output: False