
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
