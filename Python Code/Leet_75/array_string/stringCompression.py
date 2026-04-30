class Solution:
    def compress(self, chars: list[str]) -> int:
        read = 0
        write = 0 
        n = len(chars)

        while read < n:
            current_char = chars[read]
            count = 0

            while read < n and chars[read] == current_char:
                count +=1
                read +=1

            chars[write] = current_char
            write +=1

            if count > 1:
                for c in str(count):
                    chars[write] = c
                    write += 1

        return len(chars[:write])



if __name__ == "__main__":
    chars = list(input("Enter the items: ").split())
    sol = Solution()

    print(sol.compress(chars))