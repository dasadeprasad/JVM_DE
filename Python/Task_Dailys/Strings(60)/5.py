#5
#Write a Python program to get a single string from two given strings, separated by a space and swap the first two characters of each string.


def swap_first_two_chars(str1, str2):
    # Swap the first two characters of str1 and str2
    new_str1 = str2[:2] + str1[2:]  # Take the first two characters of str2 and concatenate with the rest of str1
    new_str2 = str1[:2] + str2[2:]  # Take the first two characters of str1 and concatenate with the rest of str2


    # Combine the modified strings with a space in between
    return new_str1 + ' ' + new_str2


print("Swapped strings: ", swap_first_two_chars('Aditya', 'Prasad'))  # Output: 'Praditya Adasad'
#print("Swapped strings: ", swap_first_two_chars('xyz', 'abc'))  

#Output: 'xyc abz'