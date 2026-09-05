#1
# Write a Python program to sum all the items in a list


def sum_list_items(lst):    
    # Use the built-in sum() function to calculate the sum of all items in the list.
    return sum(lst)


x=input("Enter a list of numbers separated by spaces: ")
x = [int(i) for i in x.split()]
print("Sum of list items:", sum_list_items(x))  # Output: 15

# Example usage:
# my_list = [1, 2, 3, 4, 5]
# print("Sum of list items:", sum_list_items(my_list))


#2
# Write a Python program to multiply all the items in a list.
def multiply_list_items(lst):
    result = 1
    for i in lst:
        result *= i
    return result

y=input("Enter a list of numbers separated by spaces: ")
y = [int(i) for i in y.split()]
print("Product of list items:", multiply_list_items(y))  # Output: 120

#3
#write a Python program to get the largest number from a list.

def largest_number(lst):
    # Use the built-in max() function to find the largest number in the list.
    return max(lst) 


print("Enter a list of numbers separated by spaces: ")
z = [int(i) for i in input().split()]
print("Largest number in the list:", largest_number(z))  # Output: 9  



#4
#write a Python program to get the smallest number from a list.

def smallest_number(lst):
    # Use the built-in min() function to find the smallest number in the list.
    return min(lst)


print("Enter a list of numbers separated by spaces: ")
a = [int(i) for i in input().split()]   
print("Smallest number in the list:", smallest_number(a))  # Output: 1


#5
# write a Python program to count the number of strings where the string length
#  is 2 or more and 
# the first and last character are the same from a given list of strings.    

def count_strings(lst):
    count = 0
    for s in lst:
        if len(s) >= 2 and s[0] == s[-1]:
            count += 1
    return count


print("Enter a list of strings separated by spaces: ")
b = input().split()  # Split the input string into a list of strings.
print("Count of strings with length >= 2 and same first and last character:", count_strings(b))
  # Output: 2    



  