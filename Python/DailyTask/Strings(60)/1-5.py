#1.Calculate string length.
#Q.Write a Python program to calculate the length of a string.


def string_length(s):  #Define a function that takes a string as input and returns its length

    return len(s) #return the length of the string using the built-in len() function

print("Length of string: ",string_length("Hello, World!"))  # Output: 13

"""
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

"""

#2. Count character frequency in a string.
#Q. Write a Python program to count the number of characters (character frequency) in a string


def char_frequency(s): #Define a function named char_frequency that takes one argument
    frequency = {} #Initialize an empty dictionary called frequency to store the character counts.

# Iterate through each character 'n' in the input string s
    for n in s:
        if n in frequency:
            # If 'n' is already a key, increment its value (frequency) by 1
            frequency[n] += 1
        else:
             # If 'n' is not a key, add it to the dictionary with a frequency of 1
            frequency[n] = 1

    #Return the dictionary containing the frequency of each character in the input string.
    return frequency 

# Call the char_frequency function with the string "google.com" as an argument. 
#This will count the frequency of each character in the string.

x=input("Enter a string to count character frequency: ") 
print("Character frequency: ", char_frequency(x))  # Print the resulting frequency dictionary.



#3.Get string of first and last 2 chars.
#Q.Write a Python program to get a string made of the first 2 and last 2 characters of a given string.
#  If the string length is less than 2, return the empty string instead.


# Define a function named string_both_ends that takes one argument, 'str'.
def string_both_ends(str):
    # Check if the length of the input string 'str' is less than 2 characters.
    if len(str) < 2:
        # If the string is shorter than 2 characters, return an empty string.
        return ' '

    # If the string has at least 2 characters, concatenate the first two characters
    # and the last two characters of the input string and return the result.
    return str[0:2] + str[-2:]

# Call the string_both_ends function with different input strings and print the results.
print("first and last 2 characters: ", string_both_ends('Aditya'))  # Output: 'Adya'
print("first and last 2 characters: ", string_both_ends('Ad'))          # Output: 'AdAd'
print("first and last 2 characters: ",  string_both_ends('A'))           # Output: ' ' 


#4.Replace first char occurrences with $.
#Q.Write a Python program to get a string from a given string where all occurrences
#  of its first char have been changed to '$', except the first char itself.


def replace_first_char(str):
    # Get the first character of the string.
    first_char = str[0]
    # Replace all occurrences of the first character with '$'.
    str = str.replace(first_char, '$')
    # Replace the first character with itself.
    str = first_char + str[1:]
    return str

# Call the replace_first_char function with different input strings and print the results.
print("String with replaced characters: ", replace_first_char('google'))  # Output: 'goo$le'
print("String with replaced characters: ", replace_first_char('aditya'))  # Output: 'aditya'