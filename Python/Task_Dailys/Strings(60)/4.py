
#4.Replace first char occurrences with $.
#Q.Write a Python program to get a string from a given string where all occurrences
#  of its first char have been changed to '$', except the first char itself.


def replace_first_char(str1):
    # Get the first character of the string.
    first_char = str1[0]

    # Replace all occurrences of the first character with '$'.
    str1 = str1.replace(first_char, '$')

    # Replace the first character with itself.
    str1 = first_char + str1[1:]

    #Return the modified 'str1' string.
    return str1

# Call the replace_first_char function with different input strings and print the results.
print("String with replaced characters: ", replace_first_char('google'))  # Output: 'goo$le'
print("String with replaced characters: ", replace_first_char('aditya'))  # Output: 'aditya'
