"""
How do we determine how efficient an algorithm is?
Time Complexity: how the number of operations increases as the input size increases. or, you can say the relationship between the growth of input size and the growth of the operations executed.
We use big O notation to describe the time complexity of an algorithm. the input size is represented using N or n.
Common complexities are:

    O(1) - constant time                # just one operation

EXAMPLE: get the first element in an array

def get_first_element(array):
return array[0]



    O(log n) - logarithmic time         # log n operations

EXAMPLE: the binary search algo

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1



    O(n) - linear time                  # n operations

EXAMPLE: print all elements in a list

def print_elements(arr):
    for element in arr:
        print(element)



    O(n log n) - n log n time           # n log n operations. combine both linear and logarithmic complexities

EXAMPLE: the merge sort algorithm

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


    O(n^2) - quadratic time             # n^2 operations

EXAMPLE: the bubble sort algorithm
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]



    O(2^n) - exponential time           # 2^n operations

EXAMPLE: solving the tower of hanoi problem

def tower_of_hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n-1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n-1, auxiliary, target, source)



    O(n!) - factorial time              # n! operations

EXAMPLE: generating all possible permutations of a string
def permutations(s, step = 0):
    if step == len(s):
        print("".join(s))
    for i in range(step, len(s)):
        s_copy = [char for char in s]
        s_copy[step], s_copy[i] = s_copy[i], s_copy[step]
        permutations(s_copy, step + 1)

# permutations are like all possible combinations of alphabets in the string, like, if the string is ab, the possible permutations would be ab and ba so 2 permutations.




REVIEW:

O(1) - Constant Time: One operation, regardless of input size.
O(log n) - Logarithmic Time: Logarithm of the input size operations.
O(n) - Linear Time: Operations grow linearly with input size.
O(n log n) - Linearithmic Time: Combination of linear and logarithmic operations.
O(n^2) - Quadratic Time: Operations grow quadratically with input size.
O(2^n) - Exponential Time: Operations grow exponentially with input size.
O(n!) - Factorial Time: Operations grow factorially with input size.



So, lets say we had to traverse an array that has 10 elements, here the operations grow linearly with the input size, so if we got 10 elements, we have to do 10 operations, and if we got 100 elements, we have to do 100 operations and so on. so the time complexity would be linear as in: O(n).

Say we had to access the first element of the array using the index, now that is constant, it will be one operation no matter how big or small the array is, so the time complexity would be O(1). 


now, lets have an input size and compare these complexities, so lets say the input size is 5, heres how the complexities change with the input size:

    O(1) - constant time                # 1 operation
    O(log n) - logarithmic time         # the base of log is 2, so what power does 2 need to be raised to, to get 5? 2.32 so O(log 5) = 2.32 operations (2^2.32 = 5)
    O(n) - linear time                  # 5 operations
    O(n log n) - n log n time           # log 5 was 2.32. now we just multiply that with 5, so 5 * 2.32 = 11.6 operations
    O(n^2) - quadratic time             # 25 operations
    O(2^n) - exponential time           # 32 operations
    O(n!) - factorial time              # 120 operations

so its pretty clear that constant time is the most efficient generally speaking, so like accessing a value in an array and stuff like that.
factorial time is particularly crappy since the operations increase by a whole lot depending on the input size.
"""






#   QUESTIONS:
#   when to use bst or hashTables
#   compare the time complexity of bst and hashTables and other data structures
#   what is average case time complexity and how does it differ from worst case time complexity
#   calculate complexity of bst and hashTables and avl and other data structures in find, insert, update, list_all, and delete operations, why is hashTable generally considered to be more efficient than other data structures
#   Attempt the additional questions in the data structures coding files and calculate complexity of them.
#   

