def checkVowels(string):

    string=string.lower()
    vset={"a","e","i","o","u"}
    cset=list()

    for s in string:
        if s in vset:
            cset.append(s)

    if len(cset)==0:
        return "No vowles found"
    else:
        return f"Word has {len(cset)} vowels. {cset}"

word=input("Enter the word: ")
print(checkVowels(word))