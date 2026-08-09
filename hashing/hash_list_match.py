def matching(n,m):
    hash_dict = dict()
    for i in range(0,len(n)):
        if n[i] in hash_dict: hash_dict[n[i]] += 1
        else: hash_dict[n[i]] = 1
    for num in m:
        if num<1 or num>10: print(0)
        else:   print(hash_dict.get(num,0))

y = [5,3,2,2,1,5,5,7,5,10]
x= [10,111,1,9,5,67,2]
print(matching(y,x))
