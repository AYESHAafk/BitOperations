def bitcount(n):
    count=0
    while n:
        count+=1
        n>>=1
    return count

n=int(input("Enter any number: "))
print(bitcount(n))