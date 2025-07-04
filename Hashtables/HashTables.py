# START: 4:32
# link: https://www.youtube.com/watch?v=pkYVOmU3MgA&t=5944s&ab_channel=freeCodeCamp.org
# python dictionaries are implemented using hashtables

MAX_HASH_TABLE_SIZE = 4096

data = [None] * MAX_HASH_TABLE_SIZE
for x in data:
    assert x == None

# we will have a key, which would be lets say a string, we would somehow use something to convert that key into a number, lets say the key was hex and then we somehow turned hex into a number, that turning into a number is called hashing, so once its hashed, we will have a number corresponding to that string hex. and that number is the index where the value of that key will be. so lets say hex is converted to 54, then the value associated with the key hex is at index 54 of the  data list. thats the ceoncept basically.
# there are many hashing algorithms, python dictionaries also use some method for hashing the keys and that way they fetch the value of that key through hashing

# the hashing algorithm is not important, what is important is that the hashing algorithm should be able to
# convert the key into a number that is unique for that key only, so that the value of that
# key can be stored at that index of the data list. so that when we want to fetch
# the value of that key, we can just use the hashing algorithm to convert the key into a
# number and then use that number as the index of the data list to fetch the value of that
# key. 


def getIndex(data_list, a_string):
    """
    Calculates the index in the given data list where the value corresponding to the given string should be stored.
    
    Args:
        data_list (list): The list in which the value will be stored.
        a_string (str): The string for which the index needs to be calculated.
        
    Returns:
        int: The index in the data list where the value corresponding to the string should be stored.
    """
    result = 0
    
    for x in a_string:
        result += ord(x)
    
    return result % len(data_list)


# print(getIndex(data, ""))



class BasicHashTable():

    def __init__(self, max=MAX_HASH_TABLE_SIZE):
        self.data = [None] * max
    def insert(self, key, value):
        self.data[getIndex(self.data, key)] = key, value
    def find(self, key):
        return self.data[getIndex(self.data, key)] if self.data[getIndex(self.data, key)] is not None else None
    def update(self, key, value):
        self.data[getIndex(self.data, key)] = key,value
    def list_all(self):
        return [item for item in self.data if item is not None]


# HashTable = BasicHashTable()
# HashTable.insert("Jasmine", "030700267")
# HashTable.insert("Ronald", "041841203")
# HashTable.update("Jasmine", "69423587")
# print(HashTable.list_all())
# print(HashTable.find("Jasmine"))
# print(HashTable.find("Ronald"))

# what if getIndex returns the same index for 2 keys, eg: silent and listen, what do we do then?
# these are called collisions

# print(getIndex(data, "silent"), getIndex(data, "listen"))\

# here is how to avoid collisions
# Linear Probing:
# we use linear probing, which means that we will try to insert the key at index i+1, i+2, i+3 and so on until we find an empty spot.

def get_valid_index(data_list, key):
    idx = getIndex(data_list, key)
    
    while True:
        if data_list[idx] is None:  # if its none then no problem, we can return that index
            return idx
        elif data_list[idx][0] == key:  # this is for the update case where the key user provided already exists in the list so we update its value
            return idx
        elif data_list[idx][0] != key:
            idx += 1    # if the index is not empty we will try to insert at index i+1, i+2, i+3 and so on
        elif idx == len(data_list):
            idx = 0


class ProbingHashTable():

    def __init__(self, max=MAX_HASH_TABLE_SIZE):
        self.data = [None] * max
    def insert(self, key, value):
        idx = get_valid_index(self.data, key)
        self.data[idx] = key, value
    def find(self, key):
        idx = get_valid_index(self.data, key)
        return self.data[idx] if self.data[idx] is not None else None
    def update(self, key, value):
        idx = get_valid_index(self.data, key)
        self.data[idx] = key, value
    def list_all(self):
        return [item for item in self.data if item is not None]
    def print_occupied_indexes(self):
        for idx in range(len(self.data)):
            if self.data[idx] is not None:
                print(f"{idx}: {self.data[idx][0]}")


# ProbingHT = ProbingHashTable()
# ProbingHT.insert("Jasmine", "030700267")
# ProbingHT.insert("Ronald", "041841203")
# ProbingHT.update("Jasmine", "69423587")
# print(get_valid_index(data, "Jasmine"), get_valid_index(data, "Ronald"), get_valid_index(data, "silent"), get_valid_index(data, "listen"))
# ProbingHT.insert("silent", "021342141")
# ProbingHT.insert("listen", "021342141")
# print(ProbingHT.list_all())
# print(ProbingHT.find("Jasmine"))
# print(ProbingHT.find("Ronald"))
# ProbingHT.print_occupied_indexes()
# print(ProbingHT.find("listen"))
# ProbingHT.update("listen", "1232345234643")
# print(ProbingHT.list_all())
# print(ProbingHT.find("silent"))

# implementation of python friendly interface for the hashTable, class here:
class HashTable:
    # the goal is to be able to use this just like a python dict almost
    def __init__(self, max=MAX_HASH_TABLE_SIZE):
        self.data = [None] * max
    def get_valid_index(self, key):
        # use the python built-in hash function to get the index
        return hash(key) % len(self.data)
    def __getitem__(self, key):
        # implement logic for find in this method
        idx = self.get_valid_index(key)
        return self.data[idx]
    def __setitem__(self, key, value):
        # implement the logic for insert and find both in this method
        idx = self.get_valid_index(key)
        self.data[idx] = key, value
    def __delitem__(self, key):
        # implement the logic for delete in this method
        idx = self.get_valid_index(key)
        self.data[idx] = None
    def __iter__(self):
        # implement the logic for list_all in this method
        for item in self.data:
            if item is not None:
                yield item
    def display(self):
        for item in self.data:
            if item is not None:
                print(item)
    def __len__(self):
        return len([item for item in self.data if item is not None])
    # bonus stuff: track the size of the hashTable. implement deletion using tombstones. implement dynamic resizing. implement separate chaining:
    # https://en.wikipedia.org/wiki/Hash_table




Hash = HashTable()
Hash["Jasmine"] = "030700267"
Hash["Ronald"] = "041841203"
Hash["silent"] = "021342141"
Hash["listen"] = "021342141"
Hash["listen"] = "1232345234643"
Hash.display()
print(len(Hash))

