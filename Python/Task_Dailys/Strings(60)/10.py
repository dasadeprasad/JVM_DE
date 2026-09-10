# Write a Python program to change a given string to 
# a newly string where the first and last chars have been exchanged.


def change(str):

    # Return a modified version of the input string 'str1' by rearranging its characters.
    # It takes the last character and moves it to the front,
    #  while keeping the middle characters unchanged
 return str[-1:] + str[1:-1] + str[:1]   

print(change("ABCD"))
print(change('Aditya'))

