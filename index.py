import math;


n, m = 2, 3

if n > 5 or m > 5:
    print("Es mayor que 5")
elif n < 5 and m < 5 : 
    print("Es menor que 5")
else :
    print("Es igual a 5")


for i in range(5):
    print(i)

print("Two parameters range")
for i in range(2, 6):
    print(i)

print("decrement range")
for i in range(5, 1, -1):
    print(i)


#Divisions
print("Division")
print(5 / 2)
print("Division and round (integer diviison)")
print (9 // 3)
print("Division round with int")
print( int(-3 / 2) )
print("Modulo")
print(10%3)
print("Modulo with Math")
print(math.fmod(-10,3))

#Math opertion
print(math.floor(3 / 2))
print(math.ceil(3 / 2))
print(math.sqrt(16))
print(math.pow(2,3))

#Arrays (called lists in python)
arr = [3, 5, 6]
print(arr)

#Used as Stack
arr.append(1)
arr.append(2)
print(arr)

arr.pop()
print(arr)

arr.insert(1, 7)
print(arr)

arr[0] = 0
arr[3] = 0
print(arr)


n = 5
my_arr = [1] * n
print(my_arr)
print(len(my_arr))

my_arr = [2, 3, 4, 6, 7]
print(my_arr[-1]) #gets the last value
print(my_arr[-2]) #gets second to last value
print(my_arr[1:4]) #Slice array from 1 to 3 PD: does not includes 4

#unpacking
a, b, c = [3, 6 , 7]
print(a, b, c)

#loop arrays
nums = [1, 2, 3]
#By index
for i in range(len(nums)):
    print(nums[i])
#By value
for num in nums:
    print(num)
#index and value
for i, num in enumerate(nums):
    print(i, num)

#loop simultaniusly 
arr1 = [1, 2, 3]
arr2 = [4, 5, 6]

for el1, el2 in zip(arr1, arr2):
    print(el1, el2)


#operations in array
arr = [1, 2, 3, 4]
arr.reverse()
print("Reversed array", arr)

arr = [1, 2, 3, 4]
arr.sort()
print("Sorte Array", arr)
arr.sort(reverse=True)
print("Reverse Sorted Array", arr)
arr = ["bob", "lin", "tina", "louise", "gene"]
arr.sort(key=lambda x: len(x))
print("Ordered by length: ", arr)
arr = [i*2 for i in range(5)]
print("Created from range : ", arr)
arr = [[0] * 4 for i in range(4)]
print("2D Array ", arr)

strr = "UnPerrito"
print("Substring: ", strr[2:7])

print("Conversion int: ",  int("123") + int("234"))
print("Convertion string: ", str(123) + str(123))

strings = ["sdf", "tokd34", "oskndj"]
print("Joiniing: ", "".join(strings))

#Given a number binary in string format, count the number of operations (subtract 1 if odd, divide by 2 if even) to reduce the number to 0.

from collections import deque

#DEQUEUE
queue = deque()
queue.append(1)
queue.append(2)
queue.append(3)
print(queue)
queue.popleft()
print(queue)
queue.pop()
print(queue)

queue.appendleft(5)
print(queue)

#SET
mySet = set()
mySet.add(1)
mySet.add(2)
print(mySet)
print(len(mySet))
print(1 in mySet)
mySet.remove(2)

print("Set from array: ", set([1, 2, 3]))

mySet = { i for i in range(4) }
print(mySet)


#HashMap
myMap = {}
myMap["somekey"] = 23
myMap["otherkey"] = 88

print(len(myMap))
print("somekey" in myMap)
print(myMap["somekey"])
myMap.pop("somekey")


myMap = { "bob": 43, "gene" : 11, "tina": 13 }
for key in myMap:
    print("key: ", key)

for value in myMap.values():
    print("value: ", value)

for key, value in myMap.items():
    print(key, value)

#Tuples are like arrays but inmutable (can't be modified)
myTuple = (1, 2, 3)
print(myTuple)
print(myTuple[1])
print(myTuple[-1])
#Can be used as keys for hashmap and sets
myMap = { (1, 2) : "Some Value" }
print(myMap[(1, 2)])
mySet = set()
mySet.add((1,2))
print((1, 2) in mySet)

#HEAPS for max and min
import heapq

minHeap = []
heapq.heappush(minHeap, 3)
heapq.heappush(minHeap, 4)
heapq.heappush(minHeap, 2)

#Min value will be always at index 0
print(minHeap[0])

while len(minHeap):
    print(heapq.heappop(minHeap))

#There is no max heaps by defaul
#use min heap and multiplu by -1 when push and pop
maxHeap = []
heapq.heappush(maxHeap, -3)
heapq.heappush(maxHeap, -4)
heapq.heappush(maxHeap, -2)

print(-1 * maxHeap[0])
while len(maxHeap):
    print(-1 * heapq.heappop(maxHeap))

arrHeap = [3, 5, 1, -1, 9, 0]
heapq.heapify(arrHeap)
while arrHeap:
    print(heapq.heappop(arrHeap))

def myFunc(n, m):
    return n * m

print(myFunc(3, 4))



class MyClass:
    def __init__(self, nums):
        self.nums = nums
        self.size = len(nums)
    
    def getNumsSize(self):
        return self.size
    
    def calculateEffort(self):
        return self.getNumsSize() + 4
    
myClass = new MyClass([1, 2,3 ])

    

 