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
