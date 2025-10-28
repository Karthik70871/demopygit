from functools import reduce

nums=[3,2,6,8,4,6,2,9]

evens=list(filter(lambda n: n%2==0,nums))

doubles=list(map(lambda n : n*2,evens))

print(evens)  #[2, 6, 8, 4, 6, 2]

print(doubles) #[4, 12, 16, 8, 12, 4]

sum=reduce(lambda a,b:a+b,doubles)
print(sum)   #56