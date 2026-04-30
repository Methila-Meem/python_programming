def anagramCheck(string1, string2):

    counter = {}

    for char in string1:
            counter[char]=counter.get(char, 0)+1

    for char in string2:
        if char in counter:
            counter[char]-=1
        else:
            return False
        if counter[char]<0:
            return False

    for count in counter.values():
        if count!=0:
            return False

    return True


word1= input("Enter the first word: ")
word2= input("Enter the second word: ")
print("Are the given words anagrams?", anagramCheck(word1, word2))