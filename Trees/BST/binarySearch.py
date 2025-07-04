# # July 3, 2024
# # ended: 1:10
# #https://www.youtube.com/watch?v=pkYVOmU3MgA&t=156s&ab_channel=freeCodeCamp.org





# # linear and binary search
# # linear search:
# #   - search for an element in a list
# #   - time complexity: O(n)
# # binary search:
# #   - search for an element in a sorted list
# #   - time complexity: O(log n)
# #   - only works for sorted lists

# # linear search example:
# #   - search for the number 5 in the list [1, 2, 3, 4, 5]
# #   - time complexity: O(n)
# #   - space complexity: O(1)


# def linear_search(list, target):
#     position = 0
#     while position < len(list):
#         if list[position] == target:
#             print("found the value")
#             return position
#         position += 1
#     print("Not found")
#     return -1
    
# listy = [13, 11, 10, 7, 4, 3, 1, 0]
# target = 20 # expected output is 3

# test = {
#     "input": {
#         "list": listy,
#         "target": target
#     },
#     "output": 3
# }


# tests = []
# tests.append(test)


# linear_search(**test["input"]) == test["output"]



# # Binary search example:
# #   - search for the number 5 in the list [1, 2, 3, 4, 5]
# #   - time complexity: O(log n)
# #   - space complexity: O(1)
# # systematic thinking
# # input, output, edge cases
# # communicate ideas clearly to co workers
# # convert thought into working code

# def binary_search1(list, target):
#     first = 0
#     last = len(list) - 1
#     while first <= last:
#         mid = (first+last) // 2 # double // is integer division
#         mid_number = list[mid]
#         print(f"first: {first}, last: {last}, mid: {mid}, mid_number: {mid_number}")
        
#         if mid_number == target:
#             return mid
#         elif mid_number < target:
#             last = mid - 1
#         elif mid_number > target:
#             first = mid + 1
#     return -1


# def test_location(array, query, mid):
#     print(f"mid value: {array[mid]}")
#     if array[mid] == query:
#         if mid-1 >= 0 and array[mid-1] == query:
#             return 'left'
#         else:
#             return 'found'
#     elif array[mid] < query:
#         return 'left'
#     else:
#         return 'right'

# def binary_search(array, query):
#     lo, hi = 0, len(array)-1
#     while lo <= hi:
#         print(f"first: {lo}, last: {hi}")
#         mid = (lo+hi) // 2 # double // is integer division
#         result = test_location(array, query, mid)
        
#         if result == 'found':
#             return mid
#         elif result == 'left':
#             hi = mid - 1
#         elif result == 'right':
#             lo = mid + 1
#     return -1
    


# listy = [13, 11, 10, 7, 4, 3, 1, 0]
# target = 13 # expected output is 3




# binary_search(listy, 10)


"""now to analyze the above algo
    initially we have N length
    after the first iteration, the length is halved and we have N/2
    in the second iteration, the length is halved once again so N/2^2 = N/4
    in the third iteration, the length is halved yet again so N/2^3 = N/8
    btw, we may have found the value in any of the above cases but what we analyze is the worst case so yeah, don't care about that, focus on the worst case
    in the end, at N/2^k; we will ultimately end up with only one element so N/2^k = 1 ; rearrange to get N = 2^k ; so finally k = log N.
    so binary search has time complexity O(log N)"""



# strategy:
"""state the problem clearly
    come up with inputs and outputs, cover the edge cases
    come up with a solution and state it in english
    implement solution and test with example inputs
    analyze the algorithm's complexity
    apply the right technique to overcome the inefficiency and repeat step 3 to 6
    """

# BS assignment

initial_list = [ 1, 2, 3, 4, 5]
rotated_list = [3, 4, 5, 1, 2] # rotated 3 times
# [4, 5, 1, 2, 3]
# [3, 4, 5, 1, 2]
#  [2, 3, 4, 5, 1]
rotated_list_two = [ 5, 1, 2, 3, 4]
# find out how many times it was rotated through code (3 times)
first_index = 0
last_index = len(rotated_list)
big = 0

for x in rotated_list:
    if big < x:
        big = x



count = 0

print(big)
print(rotated_list)
counter = 0
smallest = 0


# linear searching
def find_smallest_index():
    for x in range(0, len(rotated_list)):
        global smallest
        if smallest < rotated_list[x]:
            global counter
            smallest = rotated_list[x]
            counter += 1
        elif smallest > rotated_list[x]:
            break
# complexity would be simply O(N) since its all constant, just count number of iterations
find_smallest_index() 
print("this is the counter: ", counter)



def binary_search_smallest(listy, first, last): 
    if first == last:
        return first
    else:
        mid = (first + last) // 2
        # Check if mid+1 is the smallest element
        if mid < last and listy[mid] > listy[mid + 1]:
            return mid + 1
        # Check if mid is the smallest element
        elif mid > first and listy[mid] < listy[mid - 1]:
            return mid
        # Decide whether we need to go left or right
        elif listy[mid] > listy[last]:  # go right
            return binary_search_smallest(listy, mid + 1, last)
        else:  # go left
            return binary_search_smallest(listy, first, mid - 1)

# Example usage:
listy = [4, 5, 1, 2, 3]
print(binary_search_smallest(listy, 0, len(listy) - 1))  # Expected output: 3

# Additional test cases to verify correctness
test_cases = [
    ([4, 5, 6, 7, 0, 1, 2], 4),
    ([1, 2, 3, 4, 5, 6, 7], 0),
    ([6, 7, 1, 2, 3, 4, 5], 2),
    ([2, 3, 4, 5, 6, 7, 1], 6),
    ([3, 4, 5, 1, 2], 3),
    ([4, 3, 1, 2, 3], 2)
]

for listy, expected in test_cases:
    result = binary_search_smallest(listy, 0, len(listy) - 1)
    print(f"List: {listy} => Index of smallest element: {result}, Expected: {expected}")




def find_min_index(listy, first, last):
    # Base case: if there's only one element left
    if first == last:
        return first
    
    # Calculate mid index
    mid = (first + last) // 2
    
    # Recursive calls to find the smallest element in the left and right halves
    left_min_index = find_min_index(listy, first, mid)
    right_min_index = find_min_index(listy, mid + 1, last)
    
    # Return the index of the smaller element
    if listy[left_min_index] <= listy[right_min_index]:
        return left_min_index
    else:
        return right_min_index

# Example usage:
listy = [1, 4, 3, -1]
print(find_min_index(listy, 0, len(listy) - 1))  # Expected output: 3

# Additional test cases
test_cases = [
    ([4, 5, 6, 7, 0, 1, 2], 4),
    ([1, 2, 3, 4, 5, 6, 7], 0),
    ([6, 7, 1, 2, 3, 4, 5], 2),
    ([2, 3, 4, 5, 6, 7, 1], 6),
    ([3, 4, 5, 1, 2], 3),
]

for listy, expected in test_cases:
    result = find_min_index(listy, 0, len(listy) - 1)
    print(f"List: {listy} => Index of smallest element: {result}, Expected: {expected}")




# just rotate until you get it sorted, alternate solution
def reverse_rotate():
    first = 0
    last = len(rotated_list) - 1
    while rotated_list[first] > rotated_list[last]:
        temp = rotated_list[last]
        rotated_list[last] = rotated_list[first]
        rotated_list[first] = rotated_list[first+1]
        rotated_list[first+1] = rotated_list[first+2]
        rotated_list[first+2] = rotated_list[first+3]
        rotated_list[first+3] = temp
        global count
        count += 1

while True:
    if rotated_list[len(rotated_list)-1] == big:
        break
    reverse_rotate()

print(rotated_list)
print(count)