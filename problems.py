#Arrays y Hashmap

def hasDuplicate(nums): 
    seenSet = set()
    for num in nums:
        if (num in seenSet):
            return True
        seenSet.add(num)
    return False

def isAnagram(s: str, t: str) -> bool:
    firstHash = {}
    secondHash = {}
    for a in s:
        if a in firstHash:
            firstHash[a] += 1
        else :
            firstHash[a] = 1
    
    for a in t:
        if a in secondHash:
            secondHash[a] += 1
        else: 
            secondHash[a] = 1
            
    
    for key in firstHash:
        if (firstHash[key] != secondHash[key]):
            return False
    return True

def isAnagramV2(s: str, t: str):

    if len(s) != len(t):
        return False

    alphabet = [0] * 26
    for i in range(len(s)): 
        alphabet[ord(s[i]) - ord('a')] += 1
        alphabet[ord(t[i]) - ord('a')] -= 1
    
    for el in alphabet:
        if el != 0:
            return False

    return True 

def twoSum(nums, target):
    indexMap = {}
    for i, num in enumerate(nums):
        indexMap[num] = i
        difference = target - num
        if difference in indexMap and i != indexMap[difference]:
            return [indexMap[difference], i]
    
    return []

from collections import defaultdict
from typing import List

def groupAnagrams(strs: List[str]) -> List[List[str]]:
    #initializes each key of a dictionary with an empty list
    groupMap = defaultdict(list)
    for word in strs:
        alphabet = [0] * 26 #frequency array
        for s in word:
            alphabet[ord(s) - ord('a')] += 1
        alphaTuple = tuple(alphabet)
        groupMap[alphaTuple].append(word)
    return list(groupMap.values())

def topKFrequent(nums: List[int], k: int):
    buckets = [[] for _ in range(len(nums) + 1)] # +1 to adjust the base 1 numbers
    frequencyMap = defaultdict(int) #register the frequency of each num
    for num in nums:
        frequencyMap[num] += 1
    for key, value in frequencyMap.items():
        buckets[value].append(key)
    result = []
    for i in range(len(buckets) - 1, -1, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result
    return result

def encode(strs: List[str]) -> str:
    stringBuilder = []
    for el in strs:
        stringBuilder.append(str(len(el)))
        stringBuilder.append("#")
        stringBuilder.append(el)
    return "".join(stringBuilder)

def decode(s: str) -> List[str]:
    results = []
    i = 0
    while  i < len(s):
        distanceIdx = i
        while s[distanceIdx] != '#':
            distanceIdx+=1
        distance = int(s[i : distanceIdx])
        final = distanceIdx + distance
        results.append(s[distanceIdx + 1: final + 1])
        i = final + 1
            
    return results

def productExceptSelf(nums: List[int]) -> List[int]:
    n = len(nums)

    result = []
    prefix = [1] * n
    suffix = [1] * n

    for i in range(1, n):
        prefix[i] = prefix[i -1] * nums[i - 1]
    
    for i in range(n - 2, -1, -1):
        suffix[i] = suffix[i + 1] * nums[i + 1]

    for pre, suff in zip(prefix, suffix):
        result.append(pre * suff)
    
    return result

def productExceptSelfONSpace(nums: List[int]) -> List[int]:
    n = len(nums)

    results = [1] * n

    for i in range(1, n):
        results[i] = results[i - 1] * nums[i - 1]
    suffixProd = 1
    for i in range(n - 1, -1, -1):
        results[i] = results[i] * suffixProd
        suffixProd = suffixProd * nums[i]

    return results

import math

def calculate_section(i: int, j: int):
    base_i = i // 3
    base_j = j // 3
    return (base_i, base_j)

def isValidSudoku(board: List[List[str]]) -> bool:
    seen_row = defaultdict(set)
    seen_col = defaultdict(set)

    seen_section = defaultdict(set)

    for i in range(len(board)):
        row_set = seen_row[i]
        for j in range(len(board[i])):
            el = board[i][j]

            if el == ".":
                continue

            #For section
            curr_section = calculate_section(i, j)
            section_set = seen_section[curr_section]
            if el in section_set:
                return False
            section_set.add(el)
            
            #For row
            if el in row_set:
                return False
            row_set.add(el)

            #For column
            col_set = seen_col[j]
            if el in col_set:
                return False
            col_set.add(el)
    
    return True

def longestConsecutive(nums: List[int]) -> int :
    nums_lookup = set(nums)

    longest_counter = 0
    for num in nums: 
        if num - 1 in nums_lookup: 
            continue
        current_num = num + 1 
        counter = 1
        while current_num in nums_lookup:
            counter += 1
            current_num += 1 
        longest_counter = max(longest_counter, counter)

    return longest_counter

def sortedSquares(nums: List[int]) -> List[int] :
    left = 0
    right = len(nums) - 1
    for i in range(len(nums)):
        nums[i] *= nums[i]
    
    while left < right:
        if nums[left] >  nums[right]:
            curr_left = nums[left]
            nums[left] = nums[right]
            nums[right] =  curr_left
            left+=1
            right-=1
        else:
            left+=1
    return nums

#Two pointers

def isPalindrome(s: str) -> bool:
    right = len(s) - 1
    left = 0
    while left < right:
        right_text = s[right]
        left_text = s[left]
        if not right_text.isalnum():
            right -= 1
            continue
        if not left_text.isalnum():
            left += 1
            continue
        if left_text.lower() != right_text.lower() :
            return False
        right -= 1
        left += 1

    
    return True



print("Has been Seen : ", hasDuplicate([3, 4, 6, 7, 9, 5]))
print("Is anagram: ", isAnagramV2("racecar", "carrace"))
print("Two sum: ", twoSum([3, 4, 5, 6], 7))
print("Group Anagrams: ", groupAnagrams(["act","pots","tops","cat","stop","hat"]))
print("Top K Frequent elements: ", topKFrequent([7,7], 2))
print("Encoded Strings: ", encode(["a", ""]))
print("Decoded String: ", decode(encode(["a", ""])))
print("Products except self: ", productExceptSelfONSpace([1, 2, 3, 4]))
print("Is Sudoku valid: ", isValidSudoku([["1","2",".",".","3",".",".",".","."],
                                            ["4",".",".","5",".",".",".",".","."],
                                            [".","9","1",".",".",".",".",".","3"],
                                            ["5",".",".",".","6",".",".",".","4"],
                                            [".",".",".","8",".","3",".",".","5"],
                                            ["7",".",".",".","2",".",".",".","6"],
                                            [".",".",".",".",".",".","2",".","."],
                                            [".",".",".","4","1","9",".",".","8"],
                                            [".",".",".",".","8",".",".","7","9"]]))

print("Longest consecutive: ", longestConsecutive([0,3,2,5,4,6,1,1]))
print("sorted squares: ", sortedSquares([-4,-1,0,3,10]))
print("Is Palindrome: ", isPalindrome("Was it a car or a cat I saw?"))
