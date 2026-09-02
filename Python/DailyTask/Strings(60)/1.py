#1.Calculate string length.
#Q.Write a Python program to calculate the length of a string.


def string_length(s):  #Define a function that takes a string as input and returns its length

    return len(s) #return the length of the string using the built-in len() function

print("Length of string: ",string_length("Hello, World!"))  # Output: 13


 ############## or ###################

def string_length(str1):
    # Initialize a variable called count to 0 to keep track of the string's length.
    count = 0

    # Iterate through each character in the input string str1.
    for char in str1:
        # For each character encountered, increment the count by 1.
        count += 1

    # Return the final count, which represents the length of the input string.
    return count

# Call the string_length function with the argument 'w3resource.com' and print the result.
print("length of string : ",string_length('Prasad Dasade'))








