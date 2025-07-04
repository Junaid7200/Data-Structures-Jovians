# # July 18, 2024


# # binary search trees in python
# # storing a 100 million records and updating, searchin, deleting efficiently etc.

# class User:
#     def __init__(self, username, name, email):
#         self.username = username
#         self.name = name
#         self.email = email
#     def display_user(self):
#         print(f"Username: {self.username} \nName: {self.name} \nEmail: {self.email}")


# # insert, find, update and list_all (optionally: delete)

# class Userdatabase:
#     def __init__(self):
#         self.usersList = []
#     def insert(self, user):
#         if not self.usersList:
#             self.usersList.append(user)
#             return

#         i = 0
#         while i < len(self.usersList):
#             if self.usersList[i].name > user.name:
#                 break
#             i += 1
#         self.usersList.insert(i, user)
#         #print(f"{user.username} got inserted")

#     def find(self, username):
#         for x in self.usersList:
#             if username == x.username:
#                 print (f"The name of the user you are looking for is {x.name} and his/her email is {x.email}")
#                 return x
#     def update(self, user):
#         self.target = self.find(user.username)
#         self.target.name, self.target.email = user.name, user.email
#     def list_all(self):
#         return self.usersList
#     def delete(self, username):
#         self.target = self.find(username)
#         self.usersList.remove(self.target)



# # complexity: inset, update and find would be O(N), getting the list in list_all is O(1) since getting the list is constant



# # Creating 10 dummy objects
# users = [
#     User("user1", "John Doe", "user1@example.com"),
#     User("user2", "Jane Smith", "user2@example.com"),
#     User("user3", "Michael Johnson", "user3@example.com"),
#     User("user4", "Emily Davis", "user4@example.com"),
#     User("user5", "Robert Brown", "user5@example.com"),
#     User("user6", "Sophia Wilson", "user6@example.com"),
#     User("user7", "William Martinez", "user7@example.com"),
#     User("user8", "Olivia Garcia", "user8@example.com"),
#     User("user9", "James Rodriguez", "user9@example.com"),
#     User("user10", "Isabella Lopez", "user10@example.com")
# ]


# DB = Userdatabase()

# for u in users:
#     DB.insert(u)


# for x in DB.usersList:
#     print(x.username, x.name, x.email)

# DB.find("user4")


# DB.update(User("user1", "Johnnyy", "user1@example.com"))


# for x in DB.usersList:
#     print(x.username, x.name, x.email)








# BST:

# def remove_none(nums):
#     return [x for x in nums if x is not None]
# def is_bst_minmax(node):
#     if node is None:
#         return True, None, None
    
#     is_bst_left, min_l, max_l = is_bst_minmax(node.left)
#     is_bst_right, min_r, max_r = is_bst_minmax(node.right)
    
#     is_bst_node = (is_bst_left and is_bst_right and
#                 (max_l is None or node.key > max_l) and
#                 (min_r is None or node.key < min_r))
#     min_key = min(remove_none([min_l, node.key, min_r]))
#     max_key = max(remove_none([max_l, node.key, max_r]))
    
#     #print(node.key, min_key, max_key, is_bst_node)
    
#     return  is_bst_node, min_key, max_key

# class Treenode():
#     def __init__(self, key):
#         self.key = key
#         self.left = None
#         self.right = None
#     def find_height(self):
#         if self is None:
#             return 0
#         else:
#             return 1 + max(Treenode.find_height(self.left), Treenode.find_height(self.right))
#     def find_size(self):
#         if self is None:
#             return 0
#         else:
#             return 1 + Treenode.find_size(self.left) + Treenode.find_size(self.right)
#     def inorder_traversal(self):
#         if self is None:
#             return []
#         else:
#             return Treenode.inorder_traversal(self.left) + [self.key] + Treenode.inorder_traversal(self.right)
#     def display_keys(self, space='\t', level=0):
#         if self is None:
#             print(space*level + '⌀')
#             return
#         if self.left == None and self.right == None:
#             print(space*level + str(self.key))
#             return
#         Treenode.display_keys(self.right, space, level+1)
#         print(space*level + str(self.key))
#         Treenode.display_keys(self.left, space, level+1)
#     def to_tuple(self):
#         if self is None:
#             return None
#         if self.left == None and self.right == None:
#             return self.key
#         return Treenode.to_tuple(self.left), self.key, Treenode.to_tuple(self.right)
#     @staticmethod
#     def parse_tuple(data):
#         if data is None:
#             node = None
#         elif isinstance(data, tuple) and len(data) == 3:
#             node = Treenode(data[1])
#             node.left = Treenode.parse_tuple(data[0])
#             node.right = Treenode.parse_tuple(data[2])
#         else:
#             node = Treenode(data)
#         return node
#     def printKeyandChildren(self):
#         print(f"Parent: {self.key}, Left: {self.left.key}, Right, {self.right.key}")



# tree_struct = ((1, 3, None), 2, ((None, 3, 4), 5, (6, 7, 8)))

# tree_struct2 = (("alpha", "beta", "charlie"), "delta", ("echo", "foxtrot", "gregory"))
# tree = Treenode.parse_tuple(tree_struct)
# tree2 = Treenode.parse_tuple(tree_struct2)
# tree.display_keys('     ')
# print(tree.find_size())
# print(tree.find_height())
# print(tree.inorder_traversal())
# print(tree.to_tuple())

# print(is_bst_minmax(tree))
# print(is_bst_minmax(tree2))
# tree2.display_keys('        ')


class BSTnode:
    def __init__(self, key, value, left=None, right=None, parent=None):
        self.key = key
        self.value = value
        self.left = left
        self.right = right
        self.parent = parent
    # def display_keys(self, space='\t', level=0):
    #     if self is None:
    #         print(space*level + '⌀')
    #         return
    #     if self.left == None and self.right == None:
    #         print(space*level + str(self.key))
    #         return
    #     BSTnode.display_keys(self.right, space, level+1)
    #     print(space*level + str(self.key))
    #     BSTnode.display_keys(self.left, space, level+1)

def insert_node(node, key, value):
    if node is None:
        node = BSTnode(key, value)
    elif key < node.key:
        node.left = insert_node(node.left, key, value)
        node.left.parent = node
    elif key > node.key:
        node.right = insert_node(node.right, key, value)
        node.right.parent = node
    return node

def find_node(node, key):
    if node is None:
        return None
    if key == node.key:
        return node
    if key < node.key:
        return find_node(node.left, key)
    else:
        return find_node(node.right, key)

def update_node(node, key, value):
    target = find_node(node, key)
    if target is not None:
        target.value = value

def list_all(node): # in-order
    if node is None:
        return []
    return list_all(node.left) + [(node.key, node.value)] + list_all(node.right)

def is_balanced(node):
    if node is None:
        return True, 0
    balanced_left, height_left = is_balanced(node.left)
    balanced_right, height_right = is_balanced(node.right)
    balanced_tree = balanced_left and balanced_right and abs(height_left - height_right) <= 1
    height = 1 + max(height_left, height_right)
    return balanced_tree, height


def make_balanced_bst(sorted_list, start=0, end=None):
    if end is None:
        end = len(sorted_list) - 1
    if start > end:
        return None

    mid = (start + end) // 2
    key, value = sorted_list[mid]
    
    root = BSTnode(key, value)
    root.left = make_balanced_bst(sorted_list, start, mid - 1)
    if root.left:
        root.left.parent = root
    root.right = make_balanced_bst(sorted_list, mid + 1, end)
    if root.right:
        root.right.parent = root

    return root

def balance_bst(node):
    # Get all nodes in sorted order
    sorted_nodes = list_all(node)
    # Create a new balanced BST
    return make_balanced_bst(sorted_nodes)
# will serve as the values in the nodes of the bst
class User:
    def __init__(self, username, name, email):
        self.username = username
        self.name = name
        self.email = email
    def display_user(self):
        print(f"Username: {self.username} \nName: {self.name} \nEmail: {self.email}")





def display_keys(root):
        print("================================================================")
        lines, *_ = _display_aux(root)
        for line in lines:
            print(line)
        print("================================================================")
        

def _display_aux(root):
        """Returns list of strings, width, height, and horizontal coordinate of the root."""
        # No child.
        if root.right is None and root.left is None:
            line = '%s' % root.key
            width = len(line)
            height = 1
            middle = width // 2
            return [line], width, height, middle

        # Only left child.
        if root.right is None:
            lines, n, p, x = _display_aux(root.left)
            s = '%s' % root.key
            u = len(s)
            first_line = (x + 1) * ' ' + (n - x - 1) * '_' + s
            second_line = x * ' ' + '/' + (n - x - 1 + u) * ' '
            shifted_lines = [line + u * ' ' for line in lines]
            return [first_line, second_line] + shifted_lines, n + u, p + 2, n + u // 2

        # Only right child.
        if root.left is None:
            lines, n, p, x = _display_aux(root.right)
            s = '%s' % root.key
            u = len(s)
            first_line = s + x * '_' + (n - x) * ' '
            second_line = (u + x) * ' ' + '\\' + (n - x - 1) * ' '
            shifted_lines = [u * ' ' + line for line in lines]
            return [first_line, second_line] + shifted_lines, n + u, p + 2, u // 2

        # Two children.
        left, n, p, x = _display_aux(root.left)
        right, m, q, y = _display_aux(root.right)
        s = '%s' % root.key
        u = len(s)
        first_line = (x + 1) * ' ' + (n - x - 1) * '_' + s + y * '_' + (m - y) * ' '
        second_line = x * ' ' + '/' + (n - x - 1 + u + y) * ' ' + '\\' + (m - y - 1) * ' '
        if p < q:
            left += [n * ' '] * (q - p)
        elif q < p:
            right += [m * ' '] * (p - q)
        zipped_lines = zip(left, right)
        lines = [first_line, second_line] + [a + u * ' ' + b for a, b in zipped_lines]
        return lines, n + m + u, max(p, q) + 2, n + u // 2








# Creating 10 dummy objects
alpha = User("user1", "dimbo", "user1@example.com")
beta = User("user2", "aimbo", "user2@example.com")
charlie = User("user3", "mimbo", "user3@example.com")
delta = User("user4", "timbo", "user4@example.com")
echo = User("user5", "kimbo", "user5@example.com")
foxtrot = User("user6", "bimbo", "user6@example.com")
gregory = User("user7", "chimbo", "user7@example.com")
henry = User("user8", "alpha", "user8@example.com")
iota = User("user9", "zimbo", "user9@example.com")
jordan = User("user10", "yimbo", "user10@example.com")



# root = BSTnode(alpha.name, alpha)
# insert_node(root, beta.name, beta)
# insert_node(root, charlie.name, charlie)
# insert_node(root, delta.name, delta)
# insert_node(root, echo.name, echo)
# insert_node(root, foxtrot.name, foxtrot)

# root.display_keys()
# searched = find_node(root, jordan.name)
# if searched is not None:
#     print(searched.key)
# else:
#     print("User not found")

# print(list_all(root))

# print(is_balanced(root))

class nodey:
    def __init__(self, key, value):
        self.key = key
        self.value = value

root2 = BSTnode(7, alpha)
node1 = nodey(5, beta)
node2 = nodey(2, charlie)
node3 = nodey(10, delta)
node4 = nodey(9, echo)
node5 = nodey(6, foxtrot)
node6 = nodey(1, "e")
node7 = nodey(3, "t")
node8 = nodey(0, "w")
node9 = nodey(21, "u")
node10 = nodey(20, "v")
node11 = nodey(19, "g")
node12 = nodey(17, "f")
node13 = nodey(81, "d")
node14 = nodey(77, "s")
node15 = nodey(82, "m")

data = []
data.append((7, alpha))
data.append((5, beta))
data.append((2, charlie))
data.append((1, charlie))
data.append((0, charlie))
data.append((10, charlie))

tree3 = make_balanced_bst(data)
display_keys(tree3)
print(is_balanced(tree3))


insert_node(root2, node1.key, node1)
insert_node(root2, node2.key, node2)
insert_node(root2, node3.key, node3)
insert_node(root2, node4.key, node4)
insert_node(root2, node5.key, node5)
insert_node(root2, node6.key, node6)
insert_node(root2, node7.key, node7)
insert_node(root2, node8.key, node8)
insert_node(root2, node9.key, node9)
insert_node(root2, node10.key, node10)
insert_node(root2, node11.key, node11)
insert_node(root2, node12.key, node12)
insert_node(root2, node13.key, node13)
insert_node(root2, node14.key, node14)
insert_node(root2, node15.key, node15)

root2 = balance_bst(root2)

display_keys(root2)

print(is_balanced(root2))

# complexities:
# insert: O(log N) + O(N) = O(N)
# find: O(log N)
# update: O(log N)
# list_all: O(N)

# in a perfectly balanced BST, going from top to bottom, we get nodes like this: 1, 2, 4, 8...
# whats the relationship between the height and the total number of nodes:
# for a tree of k height, we have 1 node, then 2 then 4 then 8 and so on or simply 2^level = number of nodes. level 0 would be 2^0 = 1 and so on.................ultimately, we get to final level k-1 = 2^k-1
# so k is the height, the last level would be k-1 and the number of nodes on that level will be 2^k-1
# so if total number of nodes in the tree is N then N = 2^0 + 2^1 + ... + 2^k-1 (2^0 = 1)
# adding 1 to each side we get  N + 1 = 1 + 1 + 2^1 + ... + 2^k-1
# N + 1 = 2^1 + 2^1 + ... + 2^k-1
# now we can just add the first and second number on the right hand side again and again and in the end we get to 2^k-1
# so we will have N + 1 = 2^k-1 + 2^k-1 (2^k-1 + 2^k-1 = 2^k)
# finally, N + 1 = 2^k so the the height of the tree (k) is log(N + 1)
# hence, height of a balanced bst will be log(N + 1)




# we previously discussed that insertion would be log(N+1), dismissing the the constant, we get O(log N). this is the best case for insertion if we have a balanced bst. but what if the tree is skewed and like, one sided
# in that case, we would have to traverse the entire tree to find the correct spot to insert
# so, in the worst case, insertion would be O(N) where N is the number of nodes or basically the number of iterations we need to traverse to get to a null node for the new insertion
# so considering both the best and worse case, we know that the worse case is always considered in big O notation so we finally end up with O(log N) + O(N) = O(N). where O(N) is the worse case
# if we balance our tree, then we would get the best case and that would greatly decrease the time needed for insertion and make the program much more robust

# the exact same will be the case with find since we again traverse from the root node to whatever the target node is
# update also will be same as insert and find as the find function is called inside the update function, if the tree is balanced, we get O(log N), if not, we get O(N)

# as for list_all, it visits all the nodes in our tree exactly once so it is also constant so it will be O(N) whether the tree is balanced or not

# the display method and balancing methods will be O(N) since they also are visiting the entire tree, they visit each node so yeah


# btw, avl is basically a self balancing tree so the worst case of O(N) won't ever happen in an avl, hence for avl insertion, find, and update, the time complexity would be O(log N)

# turning a bst into python specific code
class BinarySearchTree():
    def __init__(self):
        self.root = None

    def __setitem__(self, key, value):
        node = find_node(self.root, key)
        if not node:
            self.root = insert_node(self.root, key, value)
            self.root = balance_bst(self.root)
        else:
            update_node(self.root, key, value)

    def __getitem__(self, key):
        node = find_node(self.root, key)
        return node.value if node else None

    def __iter__(self):
        return (x for x in list_all(self.root))

    def __len__(self):
        return len(list_all(self.root))

    def displayTree(self):
        return display_keys(self.root)




bst = BinarySearchTree()
print(len(bst))
for d in data:
    bst[d[0]] = d[1]


print(len(bst))
bst.displayTree()

for key, value in bst:
    print(key, value)

listy = list(bst)

for l in listy:
    print(l)