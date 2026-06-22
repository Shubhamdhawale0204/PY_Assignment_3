# Q6
#  WRITE A PROGRAM TO DISPLAY 
# 1. DATA TYPE
# 2. MEMORY ADDRESS
# 3. SIZE IN BYTES OF A VARIABLE ENTERED BY USER

from sys import getsizeof

print("Enter a Number by your choice : ")
x = int(input())

print("Data Type of x is :",type(x))  # For data type

print("Memory Address of x is :",id(x))  # Memory address

print("Size in bytes of x is :",getsizeof(x))  # size in bytes

