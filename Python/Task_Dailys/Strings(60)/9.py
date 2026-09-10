#9 
# Write a Python program to remove the nth index character from a nonempty string.


def remove_nth_index_char(s, n):

    f=str(s)[:n] 
    l=str(s)[n+1:]  

    return f+l  # Return the string after removing the nth index character.

print(remove_nth_index_char('Python', 2))  # Output: 'Pyton'
print(remove_nth_index_char('Aditya',5)) 
