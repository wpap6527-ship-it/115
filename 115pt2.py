def mw(words):
    c = 0
    lst=[]
    for word in words:
        if len (word)>1 and word[0]==word[-1]:
            c+=1
            lst.append(word)
    print("list of words with first and last letters same \n" , lst)  
    return c   
count = mw(['abc' , 'cbc' , 'ava' , '101' ])
print(" number of words with first and last letters same" , count)