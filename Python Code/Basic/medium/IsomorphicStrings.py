"""
Medium 8 — Isomorphic Strings

Title: Check whether two strings s and t are isomorphic (a consistent character mapping exists).
Outline: Maintain two dicts (s->t and t->s) to ensure bijection; traverse chars and validate mappings.
Complexity: O(n) time.
"""
def check_pattern(str):
    index = 0
    pattern = []
    mapping = {}

    for s in str:
        if s not in mapping:
            mapping[s]=index
            index +=1
        pattern.append(mapping[s])

    return pattern

def isomporphicStrings(str1, str2):

    if len(str1)!=len(str2):
        return False
    elif check_pattern(str1)==check_pattern(str2):
        return True 
    else:
        return False
    
#Single-pass version

def isIsomorphic(str1, str2):
    if len(str1) != len(str2):
        return False
    
    map12 = {}
    map21 = {}

    for a,b in zip(str1, str2):
        if a in map12:
            if map12[a]!=b:
                return False
        else:
            map12[a] = b

        if b in map21:
            if map21[b]!=a:
                return False
        else:
            map12[b] = a
    
    return True
    

if __name__ == "__main__":
    str1 = input("1st String: ")
    str2 = input("2nd String: ")

    print(f"\nStrings are isomorphic? --> {isomporphicStrings(str1, str2)}")


    