#11.Write a Python function that takes two lists and returns True if they have at least one common member.

def have_common_member(list1, list2):
    for item in list1:
        if item in list2:
            return True
    return False

# Example usage:
list_a = [1, 2, 3, 4]
list_b = [5, 6, 7, 3]
result = have_common_member(list_a, list_b) 
print(result)  

#Output: True


#12.Write a Python program to print a specified list after removing the 0th, 4th and 5th elements.

color = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

# Use a list comprehension to create a new list 'color' that includes elements from the original list
# but only if their index (i) is not in the specified indices (0, 4, 5)
color = [x for (i, x) in enumerate(color) if i not in (0, 4, 5)]
# Print the modified 'color' list, which excludes elements at indices 0, 4, and 5
print(color)


#13.Write a Python program to generate a 3*4*6 3D array whose each element is

array = [[['*' for col in range(6)] 
                for col in range(4)] 
                  for row in range(3)]

# Print the resulting 3D array
print(array)


#14.Write a Python program to print the
#numbers of a specified list after removing even numbers from it.

num = [7, 8, 120, 25, 44, 20, 27]
# Use a list comprehension to create a new list 'num' that includes only the elements from the original list
# where the element is not divisible by 2 (i.e., not even)
num = [x for x in num if x % 2 != 0]
# Print the modified 'num' list, which contains only odd values
print(num)


#15.Write a Python program to shuffle and print a specified list.
from random import shuffle;

# Create a list 'color' with several color strings
color = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

# Use the 'shuffle' function to randomly reorder the elements in the 'color' list
shuffle(color)

# Print the shuffled 'color' list, which will have its elements in a random order
print(color)

#16.Write a Python program to generate and print a list of the first and last 5 elements 
# where the values are square numbers between 1 and 30 (both included)

def square_numbers(start, end):
    # Use a list comprehension to create a list of square numbers between 'start' and 'end' (inclusive)
    return [x**2 for x in range(start, end + 1)]    

# Generate a list of square numbers between 1 and 30
squares = square_numbers(1, 20)

# Print the first 5 elements of the 'squares' list
print("First 5 square numbers:", squares[:5])

# Print the last 5 elemts of the 'squares' list
print("Last 5 square numbers:", squares[-5:])

#17.Write a Python program to check if each number is prime in a given list of numbers.
#Return True if all numbers are prime otherwise False.

def test(nums):
    return all(is_prime(i) for i in nums)

def is_prime(n):
    if(n==1):
        return False
    elif(n==2):
        return True
    else:
        for x in range(2,n):
            if(n%x==0):
                return False
        return True

nums=[2, 3, 4, 5, 6, 7, 8, 9, 10]
print("List of numbers:", nums)  # Output: List of numbers: [2, 3, 4, 5, 6, 7, 8, 9, 10]
print("All numbers are prime--", test(nums))  
# Output: False, since not all numbers in the list are prime (4, 6, 8, 9, 10 are not prime)



#18.Write a Python program to generate all permutations of a list in Python.

# Import the 'itertools' module, which provides various functions for working with iterators
import itertools

# Use 'itertools.permutations' to generate all permutations of the list
print(list(itertools.permutations([1, 2, 3])));

#output: [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]


#19.Write a Python program to calculate the difference between the two lists.

list1 = [1, 2, 3, 4, 5]
list2 = [1, 2, 3, 6, 7]


diffr=list(set(list1) - set(list2))  # Calculate the difference between list1 and list2 using set operations
print("Difference between two lists:", diffr)  
# Output: Difference between two lists:[4,5]

difr2=list(set(list2) - set(list1))  # Calculate the difference between list2 and list1 using set operations
print("Difference between two lists:", difr2)


totDif= diffr + difr2  # Combine the differences from both lists to get the total difference
print("Total difference between two lists:", totDif) 

#Output: Total difference between two lists: [4, 5, 6, 7]

d1=list(set(list1) | set(list2))  # Elements in either list1 or list2
print("Elements in either list1 or list2:", d1) 
# Output: Elements in either list1 or list2:
# Elements in either list1 or list2: [1, 2, 3, 4, 5, 6, 7]

d2=list(set(list1) & set(list2))  # Elements common to both list1 and list2
print("Elements common to both list1 and list2:", d2)  
#Output: Elements common to both list1 and list2: [1, 2, 3]




#20.Write a Python program to access the index of a list.

nums = [5, 15, 35, 8, 98]

# Use a 'for' loop with 'enumerate' to iterate through 'nums' 
# and obtain both the index and value of each element
for num_index, num_val in enumerate(nums):
    # Print the index and value of each element in 'nums'
    print(num_index, num_val)  
    
# Output  
""" 
 0 5
 1 15
 2 35
 3 8
 4 98
"""