def longest_word(Lword):
    word_len=[]


    for n in Lword:
        word_len.append((len(n),n))  # Append a tuple of (length, word) to the list.

    # Sort the list of tuples in descending order based on length
    word_len.sort(reverse=True) 

    #Return the first tuple, which contains the longest word and its length.
    return word_len[0]  # Return the longest word and its length.

result = longest_word(['Python', 'Java', 'C++', 'JavaScript'])
print("Longest word and its length:", result)  