class MyCustomMap:
    def __init__(self, N):
        self.size = N
        self.keys = [None] * self.size#store keys
        self.values = [None] * self.size          #store corresponding values

    def hash(self, key):
        if isinstance(key, int):
            return key
        #extract decimal part of float
        elif isinstance(key, float):
            str_key = str(key)
            if '.' in str_key:
                return int(str_key.split('.')[1])
            return 0
        elif isinstance(key, str):
            hash_code = 0
            #use 31 as the multiplier
            for char in key:
                hash_code = hash_code * 31 + ord(char)
            
            
            return hash_code
        
        
        else:
            raise Exception("The given key is not supported!")
    #compresses the hash code to fit
    '''------------------modified the put method of lab 6-------------------'''
    def put(self, key, value):
        hash_code = self.hash(key)
        h1 = hash_code % 13
        h2 = 1 + (hash_code % 11)
        
        #intial index
        index = h1 % self.size
        #to check for collisions
        if self.keys[index] is not None and self.keys[index] != key:
            i = 1  #attempt counter i
            
            #looping while slot is full and not key we are trying to update
            while self.keys[index] is not None and self.keys[index] != key:
                
                index = (h1 + i * h2) % self.size
                i += 1  
                #to stop infinite loops
                if i > self.size:
                    raise Exception("Full hash table.")
        self.keys[index] = key
        self.values[index] = value
                
    #------------------------end of new put method----------------------------
    def get(self, key):
        hash_code = self.hash(key)
        index = hash_code % self.size
        
        if self.keys[index] == key:
            return self.values[index]
        return None
    #allows for assignment syntax of a dictionary
    def __setitem__(self, key, value):
        self.put(key, value)
    #allows for retrieval syntax of a dictionary
    def __getitem__(self, key):
        return self.get(key)
# Example usage
map = MyCustomMap(11)
map.put(10, 'a')
map.put(22, 'b')
map.put(31, 'c')
map[9] = 'd'
map[15] = 'e'

print(map.get(31))
print(map[15])
print(map.get(44))
