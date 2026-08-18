#Tuples

# a = 1,2,3,4,5,
# print(type(a))
# print(a)


# #USING TUPLE() FUNCTION
# D = tuple(range(2, 60, 3))

# print(D)
# print(type(D))
# print(D[5:11])

#copy value diffrent type
# a = (22, 33, 44, 55)
# b = (55, 66, 77, 10, 77)

# x = a*10
# print(x)
# print(type(x)) # data type
# print(b.index(77)) #indexing finding
# print(sorted(b)) #sorted elements
# print(min(a))# Min values
# print(max(b))# Max value


#WAP to take a tuple of numbers from user and print its sum and avg

a = int(input("Enter the number:- "))
b = int(input("Enter the number:- "))

sum = a+b

avg = sum / 10
print("Total sum:- ",sum)
print("Total avg:- ",avg)


