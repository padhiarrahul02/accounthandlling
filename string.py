# a string is a order ,immutable and textrepresentation 

####string formating---------
# %s , .format(),f-string

data = 5.56789
full = "My Name is %.2f" % data
print(full)

name = "rakesh"
age = 30
detail = "full name is {} and {}".format(name,age)
print(detail)

name1 = "Modi"
full_name = f"My name is {name1}"
print(full_name)
