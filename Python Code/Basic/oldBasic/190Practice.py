# def wraptext(string, Maxwidth):
#     output = '\n'.join([string[i:i+Maxwidth] for i in range(0, len(string),width)])
#     return output
#
# string = input("Enter the string: ")
# width =  int(input())
#
# print(wraptext(string, width))

def print_formatted(number):
    width=len(bin(number)[2:])
    for i in range(1, number+1):
        dec=str(i).rjust(width)
        Oct=oct(i)[2:].rjust(width)
        Hex=hex(i)[2:].rjust(width).upper()
        Bin=bin(i)[2:].rjust(width)
        print(dec, Oct, Hex, Bin)

if __name__ == '__main__':
    n = int(input())
    print_formatted(n)

