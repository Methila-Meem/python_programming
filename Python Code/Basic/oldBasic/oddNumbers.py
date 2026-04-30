def oddNumber(nlist):

    nSet=set()

    for n in nlist:
        if n%2!=0:
            nSet.add(n)
    return len(nSet)

entry=input("Enter the elements: ")
numbers=list(map(int,entry.split()))
print(f"The list has {oddNumber(numbers)} odd numbers")