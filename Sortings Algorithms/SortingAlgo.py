# END:  5:55:00
# https://www.youtube.com/watch?v=pkYVOmU3MgA&t=17707s&ab_channel=freeCodeCamp.org











# mergeSort:
# Time Complexity: O(n log n)
# Space Complexity: O(n)

# quickSort:
# Time Complexity: O(n log n)
# Space Complexity: O(log n)

# heapSort:
# Time Complexity: O(n log n)
# Space Complexity: O(1)

# radixSort:
# Time Complexity: O(nk)
# Space Complexity: O(n+k)

# bucketSort:
# Time Complexity: O(n+k)
# Space Complexity: O(n+k)

# countingSort:
# Time Complexity: O(n+k)
# Space Complexity: O(n+k)

# shellSort:
# Time Complexity: O(n log n)
# Space Complexity: O(1)

# selectionSort:
# Time Complexity: O(n^2)
# Space Complexity: O(1)

# insertionSort:
# Time Complexity: O(n^2)
# Space Complexity: O(1)

# bubbleSort:
# Time Complexity: O(n^2)
# Space Complexity: O(1)

# combSort:
# Time Complexity: O(n^2)
# Space Complexity: O(1)

# gnomeSort:
# Time Complexity: O(n^2)
# Space Complexity: O(1)


# Test Cases:
nums = [7, 6, 5, 4, 3, 2, 1]
nums2 = [45, 32, 57, 98, 1, 4, 69, 31, 8]
nums3 = [1, 2, 3, 4, 7, 6, 5, 89, 21, 12, 334, 5, 6, 1, 2, 1, 4]
nums0 = []
nums4 = [1, 2, 3, 4, 5]
nums5 = [1]
nums6 = [1, 1, 1, 1, 1]
nums10 = list(range(100))
import random as rnd
rnd.shuffle(nums10)

testcases = [nums, nums2, nums3, nums0, nums4, nums5, nums6, nums10]



def checkBubbleResults():
    print("Checking Bubble Sort, Results:")
    for list in testcases:
        print(bubbleSort(list))
    
    


# the brute force solution is quite simple, it is bubble sort, we would be comparing every single element from the list with each number and then swapping if the number after it is bigger
def bubbleSort(nums):
    """
+    Sorts a list of numbers in ascending order using the bubble sort algorithm.
+
+    Args:
+        nums (List[int]): The list of numbers to be sorted.
+
+    Returns:
+        List[int]: The sorted list of numbers in ascending order.
+
+    Time complexity:
+        O(n^2), where n is the length of the input list.
+
+    Space complexity:
+        O(1), as only a single list is used for sorting.
+
+    Example:
+        >>> bubbleSort([7, 6, 5, 4, 3, 2, 1])
+        [1, 2, 3, 4, 5, 6, 7]
+    """
    nums = list(nums)   # creating a copy of the list to avoid changing the original list
    for i in range(len(nums) - 1):
        for j in range(0, len(nums) - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums
# the small numbers slowly bubble up to the top of the list and the bigger ones slowly sink down to the bottom.

#checkBubbleResults()

# analyzing bubble sort time complexity: the number of comparisons would be like the input size and in big O we basically wanna see how the time increases if the input size is increased.
# we have 2 for loops, both of length N - 1 where N is the total elements in the list. so the total number of comparisons would be: (N - 1) * (N - 1) = (N - 1)^2 =  N^2 - 2N + 1
# N - 1 and N - 1 represents both of the for loops btw and hence the total number of comparisons
# 2N + 1 are lower order, as in they are constants and we ignore constants in big O because the significance of the constants doesn't matter as we approach the worst case

# hence the time complexity would be O(N^2), which means the time required to sort the list increases quadratically.
# lets breakdown bubble sort, so in the first pass of the list, we do n - 1 comparisons and in the second pass we do n - 2 comparisons and so on until we get to the end when we do only 1 comparison.
# each pass takes 1 element to the end which is why n is being subtracted from that, look at the loops and you will get it.
# so for all of these comparisons, we would get a sum series like ∑i = 1 + 2 + 3 +... + (n−1)
# we can use arithmetic series sum: like, the sum of the first n natural numbers is n(n + 1) / 2. so in our case, the sum of the first n-1 natural numbers would be n(n - 1) / 2.
# lets say we had 10,000 elements in our list so we would get something like 10,000(9,999) / 2 = 49,995,000. we multiply that with k (k is the time taken for 1 comparison which would depend on the language and stuff)
# and we would finally end up with the time
# we don't create any new variables etc so space complexity would be O(1) because no additional space is required. technically the space complexity is O(N) since we have N elements inside the list although they aren't considered mostly.




# Insertion Sort works as follows:

# Assume the First Element is Sorted: Start with the second element and compare it with the first element. If the second element is smaller, insert it before the first element.

# Continue with the Next Elements: Move to the third element. Compare it with the elements before it and insert it into the correct position among the already sorted elements.

# Example: Sorting [7, 6, 5, 4, 3, 2, 1] using insertion sort:

# Initial Array: [7, 6, 5, 4, 3, 2, 1]

# Start with 6. Compare with 7. Since 6 is smaller, insert it before 7.
# Result: [6, 7, 5, 4, 3, 2, 1]
# Next Element: 5

# Compare 5 with 7 and 6. Since 5 is smaller than both, insert 5 before 6.
# Result: [5, 6, 7, 4, 3, 2, 1]
# Continue with 4:

# Compare 4 with 7, 6, and 5. Insert 4 before 5.
# Result: [4, 5, 6, 7, 3, 2, 1]
# Continue with 3:

# Compare 3 with 7, 6, 5, and 4. Insert 3 before 4.
# Result: [3, 4, 5, 6, 7, 2, 1]
# Continue with 2:

# Compare 2 with 7, 6, 5, 4, and 3. Insert 2 before 3.
# Result: [2, 3, 4, 5, 6, 7, 1]
# Final Element 1:

# Compare 1 with all previous elements. Insert 1 before 2.
# Result: [1, 2, 3, 4, 5, 6, 7]

# can't do this with static memory probably




def checkInsertionResults():
    print("Checking Insertion Sort, Results:")
    for list in testcases:
        print(insertionSort(list))

def insertionSort(nums):
    """
+    Sorts a list of numbers using the insertion sort algorithm.
+
+    Parameters:
+        nums (list): A list of numbers to be sorted.
+
+    Returns:
+        list: The sorted list of numbers.
+    """
    nums = list(nums)
    for i in range(1, len(nums)):  # i needs to be 1 not 0 since we start from 2nd element
        cur = nums.pop(i)
        j = i-1
        while j>=0 and nums[j] > cur:
            j -= 1
        nums.insert(j+1, cur)
    return nums

#checkInsertionResults()






# Merge Sort:
    """
    Merge Sort is a divide and conquer algorithm. It divides the input array into two halves, calls itself for the two halves, and then calls the merge() function to merge the two halves.
    lets say we have a list. [7, 6, 5, 4, 3, 2, 1]. we will first find the mid, so len(list) // 2 = 3. so index 3 is mid, as in 4
    so we split into two halves until we reach a base case condition which would be that we have an empty list or a list with just 1 element.

[7, 6, 5, 4, 3, 2, 1] = halves: [7, 6, 5] and [4, 3, 2, 1]. 
we cursively call and split again:

left list:
[7, 6, 5] = halves: [7, 6] and [5]

the recursive call on 5 would reach the base case where the list has only 1 element so that stops there. same with the rest

[7, 6] = halves: [7] and [6]

now we merge since everything would reach base case, so we merge [7] and [6] and get [6, 7]

we move up in the stack back to the previous call and get the [5] and merge again and get [5, 6, 7]

right list:
[4, 3, 2, 1] = halves: [4, 3] and [2, 1]

[4, 3] = halves: [4] and [3]

[2, 1] = halves: [2] and [1]

now we use the merge function since all the calls are at the base case, we get [1, 2]

we also get [3, 4]

moving up in the stack we get [1, 2, 3, 4]



finally after both left and right are sorted, the merge function is called again and we end up with [1, 2, 3, 4, 5, 6, 7]



as for the merge function, it would basically be joining two sorted lists. like in the above example, we had ended up with [7] and [6] in the last recursive call. now these are 1 element lists so they are sorted by default, merge function would basically compare the first elements of both lists and see which is smaller and insert that into a new list, so it would compare 7 with 6 since they are both the first elements of their respective lists, and insert 6 into a new list since 6 is smaller then 7, then it would move to the next element which doesn't exist so it appends 7 into the list and we get [6, 7]

after that we get two lists [6, 7] and [5]. so again we compare the first elements of each respective list, [6] and [5] and we see which is smaller, 5 is so we insert 5 into a new list to get [5]. now there is no element after 5 so we insert the other list after 5 since that is already sorted and we end up with [5, 6, 7]


on the other side, we end up with: 

[4, 3] = halves: [4] and [3]

[2, 1] = halves: [2] and [1]

we compare the first elements of [2] and [1] and put the smaller in a new list to get [1]. and then append 2 to get [1, 2]

similarly we compare the first elements of [3] and [4] and insert the smaller into a new list and then append and end up with [3, 4]

then we have [3, 4] and [1, 2]. we compare the first element of each list, being 1 and 3. we insert the smaller into a new list to get [1]. we then move to the second element in the where the smallest element was, so we move to [2] and then compare 2 with 3 and append the smaller element to get [1, 2]. finally since 1 of the list is empty, we simply append the other list and get [1, 2, 3, 4]

now we have [1, 2, 3, 4] and [5, 6, 7]. again, compare the first elements of each list (1 and 5) and insert the smaller into new list to get [1]. then move the pointer from 1 to the next element since we already inserted 1 and compare [2] and [5] and append the smaller one and get [1, 2]. again move the pointer to the next element since 2 has been inserted and place it at [3] and compare with 5 again insert the smaller element and end up with [1, 2, 3]. repeat once more to get [1, 2, 3, 4] and now 1 of the lists is empty so simply append the entire other list into it since that is sorted so we get [1, 2, 3, 4, 5, 6, 7].









EXTRA EXAMPLES:



Example 1: `[8, 3, 7, 1, 9, 4]`

1. Divide:
    - Find the midpoint: `mid = len(list) // 2 = 3`.
    - Split the list into two halves: `[8, 3, 7]` and `[1, 9, 4]`.

2. Conquer:
    - Recursively split these sublists until each sublist contains only one element.

    For the left sublist `[8, 3, 7]`:
    - `[8, 3, 7]` splits into `[8, 3]` and `[7]`.
    - `[8, 3]` splits into `[8]` and `[3]`.
    - The base case is reached: `[8]` and `[3]` are single-element lists.

    For the right sublist `[1, 9, 4]`:
    - `[1, 9, 4]` splits into `[1, 9]` and `[4]`.
    - `[1, 9]` splits into `[1]` and `[9]`.
    - The base case is reached: `[1]` and `[9]` are single-element lists.

3. Merge:
    - Now merge the sorted sublists to produce sorted lists:

    For the left sublist `[8, 3, 7]`:
    - Merge `[8]` and `[3]` to get `[3, 8]`.
    - Merge `[3, 8]` and `[7]` to get `[3, 7, 8]`.

    For the right sublist `[1, 9, 4]`:
    - Merge `[1]` and `[9]` to get `[1, 9]`.
    - Merge `[1, 9]` and `[4]` to get `[1, 4, 9]`.

4. Final Merge:
    - Merge the sorted left and right sublists `[3, 7, 8]` and `[1, 4, 9]`:
    - Compare the first elements: `3` and `1`. Append `1` to the new list to get `[1]`.
    - Compare `3` and `4`. Append `3` to the new list to get `[1, 3]`.
    - Compare `7` and `4`. Append `4` to the new list to get `[1, 3, 4]`.
    - Compare `7` and `9`. Append `7` to the new list to get `[1, 3, 4, 7]`.
    - Compare `8` and `9`. Append `8` to the new list to get `[1, 3, 4, 7, 8]`.
    - Append the remaining element `9` to the new list to get `[1, 3, 4, 7, 8, 9]`.

Result: `[1, 3, 4, 7, 8, 9]`


---





Example 2: `[5, 2, 9, 1, 6, 3, 8, 7]`

1. Divide:
    - Find the midpoint: `mid = len(list) // 2 = 4`.
    - Split the list into two halves: `[5, 2, 9, 1]` and `[6, 3, 8, 7]`.

2. Conquer:
    - Recursively split these sublists until each sublist contains only one element.

    For the left sublist `[5, 2, 9, 1]`:
    - `[5, 2, 9, 1]` splits into `[5, 2]` and `[9, 1]`.
    - `[5, 2]` splits into `[5]` and `[2]`.
    - `[9, 1]` splits into `[9]` and `[1]`.
    - The base case is reached: `[5]`, `[2]`, `[9]`, and `[1]` are single-element lists.

    For the right sublist `[6, 3, 8, 7]`:
    - `[6, 3, 8, 7]` splits into `[6, 3]` and `[8, 7]`.
    - `[6, 3]` splits into `[6]` and `[3]`.
    - `[8, 7]` splits into `[8]` and `[7]`.
    - The base case is reached: `[6]`, `[3]`, `[8]`, and `[7]` are single-element lists.

3. Merge:
    - Now merge the sorted sublists to produce sorted lists:

    For the left sublist `[5, 2, 9, 1]`:
    - Merge `[5]` and `[2]` to get `[2, 5]`.
    - Merge `[9]` and `[1]` to get `[1, 9]`.
    - Merge `[2, 5]` and `[1, 9]` to get `[1, 2, 5, 9]`.

    For the right sublist `[6, 3, 8, 7]`:
    - Merge `[6]` and `[3]` to get `[3, 6]`.
    - Merge `[8]` and `[7]` to get `[7, 8]`.
    - Merge `[3, 6]` and `[7, 8]` to get `[3, 6, 7, 8]`.

4. Final Merge:
    - Merge the sorted left and right sublists `[1, 2, 5, 9]` and `[3, 6, 7, 8]`:
    - Compare the first elements: `1` and `3`. Append `1` to the new list to get `[1]`.
    - Compare `2` and `3`. Append `2` to the new list to get `[1, 2]`.
    - Compare `5` and `3`. Append `3` to the new list to get `[1, 2, 3]`.
    - Compare `5` and `6`. Append `5` to the new list to get `[1, 2, 3, 5]`.
    - Compare `9` and `6`. Append `6` to the new list to get `[1, 2, 3, 5, 6]`.
    - Compare `9` and `7`. Append `7` to the new list to get `[1, 2, 3, 5, 6, 7]`.
    - Compare `9` and `8`. Append `8` to the new list to get `[1, 2, 3, 5, 6, 7, 8]`.
    - Append the remaining element `9` to the new list to get `[1, 2, 3, 5, 6, 7, 8, 9]`.

Result: `[1, 2, 3, 5, 6, 7, 8, 9]`





    """



def checkMergeResults():
    print("Checking Merge Sort, Results:")
    for list in testcases:
        print(merge_sort(list))


def merge(left, right):
    merged = [] # empty list to append the sorted elements
    
    # indexes for iterations:
    i, j = 0, 0 # i for left list and j for right list
    
    while i < len(left) and j < len(right): # use i and j and iterate until we reach the end of the list
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # the while loop ends when one the lists have been exhausted, once that happens, we simply append the other list into our sorted merged list.
    # get the remaining elements after the while loop ends. (one of the following would be empty since the while loop only ends once one the list is exhausted)
    left_remaining = left[i:]
    right_remaining = right[j:]
    
    return merged + left_remaining + right_remaining
    
def merge_sort(nums):   # assuming we have a helper function called merge
    if len(nums) <= 1:  # base case: if the list is empty or has only one element, return the list
        return nums
    
    mid = len(nums) // 2    # get the mid index of the list

    left = nums[:mid]       # get the left half of the list
    right = nums[mid:]      # get the right half of the list
    
    # solve for the 2 halved lists
    left_sorted, right_sorted = merge_sort(left), merge_sort(right)
    
    sorted_nums = merge(left_sorted, right_sorted)  # merge the 2 halved lists

    return sorted_nums


#checkMergeResults()

"""
Merge sort complexity analysis:
tip: recursive functions are hard to analyze so add some print statements to see how it iterates and how deep the recursion goes

firstly, each merge_sort will call the merge_sort twice (once for left list and once for right list). additionally, each merge_sort also invokes the merge function once
one merge function is used to combine the two halved arrays from two merge_sort functions

all it boils down to is that each merge_sort is calling itself and then calling merge

so lets first analyze the complexity of merge function, in merge, two main operations are happening. which are:

        if left[i] <= right[j]:
            merged.append(left[i])

as in, comparing two values and then appending into list. appending happens every time comparison happens so its simple, we gotta see how many times the comparison happens to find the number of operations
we simply gotta count the comparisons. so how many times are we comparing? well, we are comparing elements of the list, so worse case would be that we compare every single element of each respective list. so simply, we need the size of the list, now in merge, we are using the left half and right half and comparing elements of those two halved lists. we can simply combine both and see the number of elements or we can just look at the original list and see the number of elements in that list, regardless, we just need to know the number of elements, lets say the number of elements combined is n. so in the worst case, we gotta run n amount of comparisons. and that means, in big O notation, we can say O(n) is the time complexity, as in linear complexity, the number of operations increase with the size of the input, we got 10 elements in a list, thats 10 comparisons, and so on. simple

so, merge: O(n)

the recursive tree of merge function would be something like this:

                                                                        merge  
                                                                    /         \
                                                                merge/2          merge/2
                                                                /    \        /    \

basically, the first time we call merge_sort, we call it with n elements, since we halve the original list which would be the total list, so if we had [1, 2, 3, 4, 5, 6, 7, 8] then n = 8 in first iteration. after that merge_sort is called on the half of that so n/2 and then so on like that we keep halving like n/4 and then n/8 and so on until the base case is met which is that we have literally 1 element left in the list



so, it would look something like this
n
n/2
n/4
n/8
n/16
and so on until we get the base case which is a list of 1 element


so the first time we call merge we have
n elements 
n = n   # full list
second time:
n/2 elements
2 * n/2 = n # halved lists

third time:
n/4 elements
4 * n/4 = n # further halved

fourth time:
n/8 elements 
8 * n/8 = n # further halved
and so on until we literally can't divide the lists further and have only 1 element left in the list

and so, the last case would be
1 element
1 * n = n # base case reached

thats how the recursive tree would be, and each of these call would be calling their own merge function. at the end we would be calling merge with 1 element which is why we have 1 * n = n, that 1 is the merge function being called and then we recursively move up and call merge with n/8 elements and then with n/4 elements and so on
so when we have 1 element, merge is called once, when we have n/8 elements, merge is called 8 times, when we have n/4 elements, merge is called 4 times, and so on. so at every single level of the tree, no matter how you do it, the total number of comparisons would be n

look at it like this, n is the elements in the list, say n = 8:                                                               comparisons made per recursive level
                                                                      8                     # merge called 1 time as in         1 * 8/1 = 8
                                                                    /    \
                                                                   4       4                # merge called 2 times as in        2 * 8/2 = 8
                                                                /  \    /     \
                                                               2    2   2      2            # merge called 4 times              4 * 8/4 = 8
                                                            /  \  /  \  /  \   / \
                                                            1   1 1   1 1   1  1  1         # merge called 8 times              8 * 8/8 = 8

so, on each level of the recursive tree, from bottom to top, merge is called and always, in the worse case, n amount of comparisons are made

so lets say the height of this recursive tree is h, then the total number of comparisons in the entire tree would be n * h

so in our example, we have a tree of 4 levels so h = 4 and n was equal to 4 so 8 * 4 = 32 comparisons are made in the entire tree

but how do we calculate the height of the tree, we can't build it out like this every single time right? well, at the leaf node level, we have n amount of leaf nodes, as in 8. so we can say 2^h-1 = n or for our example 2^4-1 = 8. but we found n there, not h, the inverse of exponents is log so we would get h = log n + 1. dismiss 1 as constants are irrelevant in big O and we get log n. and the complexity of merge was O(n)
combining both complexities together, we finally get O(n log n)


remember, the list size is going like n, n/2, n/4, n/8 ... 1 a

"""






"""
A BETTER EXPLANATION:

the merge sort algorithm has 3 steps:

Divide: Split the array into two halves.
Conquer: Recursively sort each half.
Combine: Merge the two sorted halves into one sorted array.

Divide: dividing the array would be O(1) as in constant time as we simply calculate the mid point of the array and then split the array in two halves
Merge: Merging two sorted arrays involves comparing elements and appending them to the result array. This operation takes linear time O(n) because each element in the array will be processed exactly once.


When we split the array, we keep halving it until we reach arrays of size 1:

At the top level, we have the original array of size n
At the next level, we have two sub-arrays of size n/2
Then, four sub-arrays of size n/4, and so on.

The number of levels (height h) in this tree is log n (with base 2 as usual) because the tree is being halved at each level. so height of tree is log n

explanation of log n with base 2:

if 2^k = n then log n = k. this means that log n is the number of times you can divide n by 2 before reaching 1
for examples:
2^8 = 256   ;   log 256 = 8

1. 256/2 = 128
2. 128/2 = 64
3. 64/2 = 32
4. 32/2 = 16
5. 16/2 = 8
6. 8/2 = 4
7. 4/2 = 2
8. 2/2 = 1

so, we did it 8 times and got 1, should be enough to prove the concept

so if our list is of 32 elements, then we divide it log n times to reach 1

1. 32/2 = 16
2. 16/2 = 8
3. 8/2 = 4
4. 4/2 = 2
5. 2/2 = 1
and 2^5 = 32

so in our example:

                                                                      8                     # merge called 1 time as in         1 * 8/1 = 8
                                                                    /    \
                                                                   4       4                # merge called 2 times as in        2 * 8/2 = 8
                                                                /  \    /     \
                                                               2    2   2      2            # merge called 4 times              4 * 8/4 = 8
                                                            /  \  /  \  /  \   / \
                                                            1   1 1   1 1   1  1  1         # merge called 8 times              8 * 8/8 = 8

the value of n for us is 8, so we can easily find the height of our tree in the same way as well, simply with log n. but the issue is, log 8 = 4 and we have 4 levels actually if we draw it all out like above

this is cz log n counts the halvings, it doesn't count the original level, as in level 0. which is why, as a general rule, we add 1 and we have log n + 1 as the exact formula to find the height of the tree
the tree with n = 32 wouldn't have height 5, it would have height 6 and same with the other examples

log n is the number of halvings
log n + 1 is the height of the tree

but constants are always ignored in big O hence we end up with log n


regardless, going back to the steps in our algo, we had:


Divide: Split the array into two halves.
Conquer: Recursively sort each half.
Combine: Merge the two sorted halves into one sorted array.

and now we have all the complexities:

divide: O(1)
conquer: O(log n)
combine: O(n)

hence the total complexity of the algorithm would be n log n or O(n log n) i should say


in the simplest words, each level of the tree takes O(n) time and there are a total of log n levels so we end up with O(n log n)


so we have [8,7,6,5,4,3,2,1] so n = 8
we know that merge function would be O(n) regardless
and we know that the height of the tree would be log n

so n log n or 8 log 8 = 32  (the answer would be 24 if we dont do the + 1 but you gotta consider + 1 to get the exact calculation. in big O, we are focusing on the dominant term and ignoring constants and lower-order terms because they don't significantly impact the growth rate for large n.)

"""




# additional questions and exploration into merge sort:
# k-way merge sort
# counting inversions in an array
# merge sort and insertion sort hybrid algo




# QUICK SORT

"""
now merge sort is pretty decent but in terms of space complexity, it does require us to create new variables and allocating more memory

so we gotta find a way to avoid the extra memory allocation. thats where we get quick sort, quick sort basically sorts the list in place

steps of quick sort:
pick a random element as a pivot in the array, lets say we pick the last element
arrange the entire list around the pivot such that values less then or equal to the pivot are before it, and values larger then the pivot are after it
say we have: [9, -3, 5, 2, 6, 8, -6, 1, 3]

we pick 3 as pivot an put it in center and follow the pivot rule mentioned above to get:

[-3, 2, -6, 1]  [3]   [8, 5, 9, 6]

again we pick pivot from the first list, it would be 1. and from the last list, it would be 6 and repeat

"""
# instead of passing sublists, we pass a start and end index so we can access the list without creating all those additional variables

# the partition function:
# say we have [1, 5, 6, 2, 0, 11, 3]
# now we choose a pivot it could be random so anything, but lets grab the last element every time to keep it simple
# pivot = 3
# now we want 2 pointers, one at the start and one at the end, or in our case, since pivot is at the end, we would have the last point right before pivot. so 1 is one pointer and then 11 is the other pointer
# the condition is quite simply, if the left pointer value is smaller, we move the pointer to the next value, so 1 < 3 so we move the pointer from 1 to the next element, as in 5
# then we do the same thing again, see if the left pointer value is smaller then the pivot, so 5 < 3 so this time, it is not smaller actually, so in this case, we let the left pointer stay on 5 and check the right pointer, which is on 11, we see the right pointer value is bigger then the pivot, as in 11 > 3 so we move the left pointer 1 step backwards, basically the pointer is now pointing at 0, not 11
# once again we go to the left pointer and check if it is smaller then the pivot, so 5 < 3, again failed so we again move to the right pointer and check if the right pointer value is greater then the pivot, as in 0 < 3, now this time, we failed here as well, so if both left pointer and right pointer conditions are not met, we swap the elements, as in swap 0 and 5, we get:
# [1, 0, 6, 2, 5, 11, 3]    # 5 and 0 swapped
# again we check the left pointer and it is smaller then pivot so we move the left pointer one step forward, to 6
# again we check the left pointer and this time it is not smaller then pivot so we check right pointer, which is at 5 and that is greater the pivot so we move the right pointer one step backwards to 2
# again we check the left pointer and it is not smaller then the pivot and then we check the right pointer at 2 and this is not greater then pivot hence both conditions are not met so we swap 6 and 2
# [1, 0, 2, 6, 5, 11, 3]    # 6 and 2 swapped
# again we check the left pointer which is at 2 now which is smaller then the pivot so we move it one step ahead, but this time, when we move it, it points to 6, and the right pointer is also pointing to 6. and that was our base case, both pointers pointing at the same element. so as our final step, we see that both pointers are pointing at the same element so we swap the pivot with this element, this element being 6 btw
# we get: [1, 0, 2, 3, 5, 11, 6]    # 6 and 3 swapped and hence, the pivot, which was 3, is now in the middle of the array as we wanted




def checkQuickResults():
    print("Checking Quick Sort, Results:")
    for list in testcases:
        print(quickSort(list))


def partition(nums, start=0, end=None):
    if end is None:
        end = len(nums) - 1
        # get the left and right pointers
    left = start
    right = end-1
    
    # iterate until start and end pointer point to the same element
    while right > left:
        # inc left if element is less then or equal to pivot
        if nums[left] <= nums[end]:
            left += 1
        # dec right if element is greater then pivot
        elif nums[right] > nums[end]:
            right -= 1
        # swap the elements if both both left and right conditions are not met
        else:
            nums[left], nums[right] = nums[right], nums[left]
    if nums[left] > nums[end]:
        nums[left], nums[end] = nums[end], nums[left]
        return left
    else:
        return end
def quickSort(nums, start=0, end=None):
    if end is None:
        nums = list(nums)
        end = len(nums) - 1
    
    if start < end:
        pivot = partition(nums, start, end)
        quickSort(nums, start, pivot - 1)
        quickSort(nums, pivot + 1, end)
    return nums



checkQuickResults()

"""
complexity analysis of quick sort:
lets first consider the average time complexity instead of the worst case complexity. so lets say that one average, the partition function is able to divide up the array into roughly equal parts
if so then we can just say that the array is being halved each time and we have already studied that if that is the case then the levels of the recursive tree would simply be log n + 1
and as for the partition function, it works very similar to the merge function and simply compares each element of the list and then swaps or moves the pointer so the complexity for the partition function would simply be O(n) as in linear.
so, as far as average time complexity is concerned, we end up with the same thing as merge sort and get O(n log n) time complexity. but, this is IF you are partitioning the array into roughly equal parts


The worst case occurs when the pivot is the smallest or largest element every time, leading to highly unbalanced partitions. For instance, always picking the smallest element as the pivot means all elements except the pivot end up on one side.
In such a scenario, the array is not effectively halved, and we have to sort an array of size n - 1, then n - 2, and so on, leading to a depth of the recursion tree being n instead of log n. now, even here, each level would have n number of comparisons, but the depth is different now, its not log n, its n. So there would be O(n) comparisons for n levels. so before it was O(n) * O(log n) ; now it is O(n) * O(n).
which of course is O(n^2), so as bad as bubble sort basically

but then again, with a good strategy of picking pivots, we can avoid this worst case and have basically the best algo for sorting
"""
# two good methods to pick pivots are
# random pick
# picking median or medians