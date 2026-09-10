
def find_longer_words(n,str):

     word_len=[]

     txt=str.split()

    #Iterate through each word 'x' in the list of words 'txt'
     for x in txt:
          
          if len(x)>n:
               word_len.append(x)  
              #Append the word to the list if its length is greater than 'n'.
      
     return word_len  #Return the list of words longer than 'n'.

print(find_longer_words(3, "The quick brown fox jumps over the lazy dog"))