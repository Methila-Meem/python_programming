"""
Top K Frequent Elements

Title: Return the k most frequent elements from nums.
Outline: Use Counter, then most_common(k) or build bucket sort by frequency. If not allowed, use heap.
Complexity: O(n + k log n) typical with heap, or O(n) with bucket sort.
"""

def most_frequent(nums, k):
    counter = {}
    for num in nums:
        if num not in counter:
            counter[num]=counter.get(num, 0)+1
        else:
            counter[num]+=1

    sorted_counter = sorted(counter.items(), key=lambda x:x[1], reverse=True)

    top_k_elements = [key for key, value in sorted_counter[:k]]
    return top_k_elements

if __name__ == "__main__":
    nums = list(map(int, input().split()))
    k = int(input())

    print(f"Top {k} frequent elements are: {most_frequent(nums, k)}")