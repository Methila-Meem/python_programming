def primeChceck(x):
    if x<=1:
        return "not a prime."
    for i in range(2,x):
        if x%i==0:
            return "not a prime."

    return "a prime."


num=int(input("Enter a number: "))
print("The number is", primeChceck(num))