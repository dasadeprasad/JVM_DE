#Write a Python program to find the first appearance of the substrings 'not' and 'poor' 
# in a given string. 
#If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'.
# Return the resulting string.


def replace_not_poor(s):
    not_index = s.find('not')
    poor_index = s.find('poor')

    if not_index != -1 and poor_index != -1 and not_index < poor_index:
        return s[:not_index] + 'good' + s[poor_index + 4:]
    else:
        return s


print(replace_not_poor('The lyrics is not that poor!'))  
# Output: 'The lyrics is good!'

print(replace_not_poor('The lyrics is poor!'))     
#output: 'The lyrics is poor!'