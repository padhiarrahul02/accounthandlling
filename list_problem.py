# # mutable order collection of data types
# #  Remove duplicate from a list-------

# a = [1,2,3,4,5,6,2,3,5,4]
# # unique_list = []

# #1.for i in a:
# #     if i not in unique_list:
# #         unique_list.append(i)
# # print(unique_list) 

# #2. a = [1, 2, 3, 2, 4, 1, 5]
# # b = list(dict.fromkeys(a))
# # print(b)

# #3. b = list(set(a))
# # print(b)
# # from collections import Counter
# # b = list(Counter(a).key())
# # print(b)


# # find second largest number in a list
# # i = [10,20,30,40,50]
# # i = list(set(i))
# # i.sort()
# # print(i[-2])


# # Reverse a list 
# ist = [1,2,3,4,5]
# # b = ist[::-1]
# # print(b)
# ist.reverse()
# print(ist)

# #conver string to a list 
# name = "python"
# chars = [ch for ch in name]
# print(type(chars)) 


# shop = [1,2,3,4,5,6,7,8,9,10]
# # if "mango" in shop:
# #     print("yes")
# # else:
# #     print("no")

# # print(len(shop))
# # shop.append("lemon")
# # shop.pop()
# # shop.remove("orange")
# # del shop[0]
# shop.reverse()
# shop.sort()

# #Concatenation method
# my_list = [0] * 5
# my_list2 = [2] * 2
# new_list = my_list + my_list2
# print(new_list)


# #Slicing method

# num = [2,3,4,5,6,7,5,8,9,3,4,5,7]
# a = num[1:2]
# print(a)



# Question -1
""" what is a list in pyhton?
 --a list is a mutable,order collection that store different data type....."""
# Question -2
"""how do you create an empty list?
-- a = []
   b = list()function....."""

# Question - 3
'How to insert an element at a specific index?'
"""a = [1,2,3,4,5,6]
a.insert(1,99)
print(a)"""

# Question - 4
'How to remove an element by value?'
"""a = [1,2,3,4,5]
a.remove(2)
print(a)"""

# Question - 5
'How to delete a list element?'
"""a = [2,3,4,5,6,7,8]
del a[1]
print(a)"""

# Question - 6
'how to delete the entire list?'
"""a = [2,3,5,6,7,8]
a.clear()
print(a)

b = [30,20,40,40,10]
del b[:]
print(b)"""

# Question - 7
'how to find length of a list?'
"""c = ["trade","name","lenovo"]
print(len(c))"""

# Question - 8
'how to check if a element exit or not?'
"""b = ["rahul",2,5,5,6,8,9]
if 2 in b:
    print("yes")
else:
    print("no")"""
    
# Quesiton - 9
'How to find index of an element?'
"""a = [3,4,5,6,7,9]

print(a.index(5))"""

#Question -10
'how to count occurrences?'
"""f = ("rahul","himanshu","rajesh","ramesh","rahul")
print(f.count("rahul"))"""

#Question -11
'what is list comprehension?'
'''List comprehension is a short and clean way to create a new list from an existing iterable (like list, range, string) using a single line of code.'''
"""number = [2,4,5,6,7,8]
squeare = [i*i for i in number]
print(squeare)"""

"""squares = [x*x for x in range(1, 6)]
print(squares)

even = [x for x in range(1, 11) if x % 2 == 0]
print(even)"""

#Question - 12
'convert normal loop to list comprehension?'
"""empty = []
for i in range(6):
    empty.append(i)
print(empty)"""
"""result = [x for x in range(5)]
print(result)"""
"""number = int(input("Enter a number to find its even or oddd::"))
result = ["even" if i % 2 == 0 else "odd" for i in range(1, number+1) ]
print(result)"""
#Q - 13
'how to find sum of list element'
"""total= [25,25]
print(sum(total))"""

#Q - 14
'HOW to fix max(),min()?'
"""total = [10,20,30,40]
print(max(total),min(total))"""

#Q - 15
'how to remove duplicate from a list?'
"""number =["rahul","adi","rahul","ganesh"]
duplicate = list(set(number))
print(duplicate)"""

#Q -16
'Find second largest element?'
"""number = [5,10,20,30,40,50,50,10]
number.sort(reverse=False)
print(number)
# number = list(set(number))
# print(number[-2])"""

#Q -17
'Find second largest element?'
"""LIST = ["rahul"]
list1 = [2,4,5,7,8]
c = LIST + list1
print(c)"""

#Q -18
'how to check list is empty?'
"""a = []
if not a:
    print("empty")"""

#Q -19
'How to flatten a list?'
"""a = [[1, 2], [3, 4], [5, 6]]
flat = [num for sublist in a for num in sublist]
print(flat)

b = [[10,9],[8,7],[6,5],[4,3],[2,1]]
flattening = [num for sublist in b for num in sublist]
print(flattening)"""

#Q -20
'Convert list to string?'
"""b = ["rahul","nikhil","prabhas"]
c = "  ".join(b)

print(c)"""

#Q - 21 
'How to check list equality?'
"""a = [2,2,2]
b = [2,2,2]
if a == b:
    print("both are equal")
else:
    print("not equal")"""
#Q - 22
'How to unpack list?'
"""a,b,c = [5,6,3]
print(a,b,c)"""


