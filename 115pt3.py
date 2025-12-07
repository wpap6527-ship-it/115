l = [1,2,5,6,7,8,4,2,7,6,3,5,1,8,5]
print("original list: " , l)


count = 0
for i in l:
    count+=i
avg = count/len (l)
print("sum =", count)
print("average =" , avg)
l.sort()
print("smallest ellement is :" , l[0])
print("smallest ellement is :" , l[-1])


