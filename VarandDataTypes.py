a = 1000
b = 1000
c = 10
d = 10

print(a == b)
print(a is b)
print(c == d)
print(c is d)
# The Boolean Opretor used check of the data is equal or not.

x = 5
y = 2
z = x//y
print(type(z)) 
# I changed data of y because it absolutly it become float type. then i changed the operator divison to floor divison


g = True + True + True + True + True
print(g)
# I decleard G variable and assign 5 True value using + Operator. The Result becomes 5 type(int()) because True is essentially 1 and False is essentialy 0 

f = "Python"
print(f.replace("P", "J"))
# I used replace method for convert "P" to "J"

a = [1, 2, 3]
b = a
b[0] = 99
print(b)
# The output will be [99,2,3] because at first b assigned a values then the used conversing mathod to change the value of first array
# if we will do same with tuple it will be throw error because it is imutable

x = [1, 2, 3]
y = x.copy()
print(x == y)
print(x is y)
print(id(x))
print(id(y))
# I copied the x value in y using copy() mathod
# Then i compared x and y using == operator the result shows True because x and y values are same 
# Then i compared x and y using is mathod the result show False becasue Values are same but Locations are diffrent
# Then i use id() method for check the location


# Method A: Using the complex() constructor
z = complex(5, 3)
# Method B: Using literal notation (5 + 3j) would also work

# 2. Extract the parts
real_part = z.real
imag_part = z.imag

# 3. Print the values
print(f"Complex Number: {z}")
print(f"Real Value: {real_part}")
print(f"Imaginary Value: {imag_part}")

# 4. Print the types
print(f"Type of Real: {type(real_part)}")
print(f"Type of Imaginary: {type(imag_part)}")

a = 256
b = 256
print(a is b)

x = 257
y = 257
print(x is y)

# When Python reads a whole file at once, the compiler is smart. It notices you used the number 257 twice in the same block of code and optimizes it by making both variables point to the same object to save memory. However, the logic explained above (True/False) is the "official" rule regarding the Python runtime environment.
