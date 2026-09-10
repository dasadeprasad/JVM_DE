#6
#Write a Python program to add 'ing' at the end of a given string (length should be at least 3).
#  If the given string already ends with 'ing', 
# add 'ly' instead. If the string length of the given string is less than 3, leave it unchanged.

x=input("Enter a string: ")

def add_ing_or_ly(s):
    if len(s) < 3:
        return s
    elif s.endswith('ing'):
        return s + 'ly'
    else:
        return s + 'ing'

    
print("Modified string: ", add_ing_or_ly(x)) 
 # Print the modified string based on the conditions.