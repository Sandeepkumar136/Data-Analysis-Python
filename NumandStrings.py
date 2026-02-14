print(-17//3)
# I used floor division operator for get the result of -17//3.
# The result is -6 because floor division rounds down to the nearest whole number.

print(0.1 + 0.2 == 0.3)
# I used == operator for compare the result of 0.1 + 0.2 with 0.3.
# The result is False because of the way floating-point numbers are represented in computers,
# which can lead to precision issues. The sum of 0.1 and 0.2 does not exactly equal 0.3 due to these representation limitations.

print(2 ** 3 ** 2)
# I used the exponentiation operator (**) to calculate 2 raised to the power of 3 raised to the power of 2.
# The result is 512 because of the right-associative nature of the exponentiation operator.
# It is evaluated as 2 ** (3 ** 2) which is 2 ** 9, resulting in 512.

str1 = "Hello"
print(str1[0]=="H")
# I used indexing to access the first character of the string "Hello" and compared it with "H" using the == operator.
# The result is True because the first character of "Hello" is indeed "H".

print('5'*3)
#print('5'+3) #it will raise an error because we cannot concatenate a string and an integer.
# I used the * operator to repeat the string '5' three times, resulting in '555'.
# The second line will raise a TypeError because you cannot concatenate a string ('5') with an integer (3) using the + operator.


print("Hello\nWorld")
print(r"Hello\nWorld")
# I used \n to create a new line in the first print statement, resulting in:
# Hello
# World
# In the second print statement, I used a raw string (indicated by the r prefix) to prevent the \n from being interpreted as a newline character, resulting in:
# Hello\nWorld


print("Programming"[:-4])
# I used slicing to extract a portion of the string "Programming". The slice [:-4] means to take all characters from the beginning of the string up to (but not including) the last 4 characters.
# The result is "Program" because it takes the first 7 characters of the string,
# which are "P", "r", "o", "g", "r", "a", and "m". The last 4 characters ("m", "i", "n", "g") are excluded from the result.

print("Python"[1:5])
# I used slicing to extract a portion of the string "Python". The slice [1:5] means to take characters starting from index 1 up to (but not including) index 5.
# The result is "ytho" because it takes the characters at indices 1, 2, 3, and 4, which are "y", "t", "h", and "o". The character at index 5 ("n") is excluded from the result.

print("10" + str(5))
print(10 + 5.0)
# I used the + operator to concatenate the string "10" with the string representation of the integer 5, resulting in "105".
# In the second line, I used the + operator to add the integer 10 and the float 5.0, resulting in 15.0 because when adding an integer and a float, the result is promoted to a float.

