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
        result = result * i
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


#6
#Write a Python program to get a list, sorted in increasing order by the last element
#  in each tuple from a given list of non-empty tuples

def last_element(n):
    return n[-1]  # Return the last element of the tuple.

def Sort_Tuple(tuples):
    print("Original list of tuples:", tuples)  # Print the original list of tuples.
    # Sort the list of tuples based on the last element.
    print("Sorted list of tuples by last element:", sorted(tuples, key=last_element))  
    return sorted(tuples, key=last_element)  # Sort the list of tuples based on the last element.

x=Sort_Tuple([(2, 4), (1, 2), (4, 1),(2,3)])
print("Sorted list of tuples by last element:", x)  

# Output: [(1, 2), (4, 4), (2, 5)]

# ----------------- OR ---------------------------     
                       
  #Defie a function to sort the list of tuples based on the last element of each tuple.
def sort_by_last_element(lst):
    return sorted(lst, key=lambda x: x[-1])  # Use a lambda function to specify the last element as the sorting key.

d=input("Enter a list of tuples separated by spaces (e.g., (1,2) (3,4)): ")
# Convert the input string into a list of tuples.
print("Sorted list of tuples by last element:", sort_by_last_element((d)))  # Output: [(2, 3), (1, 2), (3, 4)]


#Q 7
# Write a Python program to remove duplicates from a list.

#Defining list
a = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]

uni=[]
dup=set(a)  # Convert the list to a set to remove duplicates.

# Convert the set back to a list and print it. Output: [40, 10, 80, 50, 20, 60, 30]
print("Set:", list(sorted(dup)))  

for i in a:
    if i not in dup:
        uni.append(i)  # Append unique elements to the new list.
        dup.add(i)  # Add the element to the set to track duplicates.

print("duplicates:",sorted(dup))
print("unique:",uni)          # Output: [10, 20, 30, 50, 60, 40, 80]

# Output: [10, 20, 30, 50, 60, 40, 80]
    
#Q8
# Write a Python program to check if a list is empty or not.

#Defining empty list
l=[] 

if not l:
        print("List is empty")  # Output: List is empty
else:
        print("List is not empty")  # Output: List is not empty



#Q9
#Write a Python program to clone or copy a list.

og_list = [1, 2, 3, 4, 5]

# Method 1: Using the list() function
cloned_list1 = list(og_list)

# Method 2: Using slicing
cloned_list2 = og_list[-1:]  # This creates a shallow copy of the list using slicing.

print("Original list:", og_list)  # Output: [1, 2, 3, 4, 5]
print("Cloned list using list():", cloned_list1)  # Output: [1, 2, 3, 4, 5]
print("Cloned list using slicing:", cloned_list2)  # Output: [1, 2, 3, 4, 5]


#Q10
#Write a Python program to 
#find the list of words that are longer than n from a given list of words.


def find_longer_words(n,str):

     word_len=[]

     txt=str.split()

    #Iterate through each word 'x' in the list of words 'txt'
     for x in txt:
          
          if len(x)>n:
               word_len.append(x)  
              #Append the word to the list if its length is greater than 'n'.
      
     return word_len  #Return the list of words longer than 'n'.

print(find_longer_words(3, "The quick brown fox jumps over the lazy dog"))