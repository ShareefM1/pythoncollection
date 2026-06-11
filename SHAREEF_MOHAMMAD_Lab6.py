class MyCustomMap:
    def __init__(self, N):
        self.size = N
        self.keys = [None] * self.size#store keys
        self.values = [None] * self.size          # variable to store values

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
    def put(self, key, value):
        hash_code = self.hash(key)
        index = hash_code % self.size
        #raise exception if collision happens
        if self.keys[index] is not None:
            raise Exception("Collision: Index is already occupied")
            
        self.keys[index] = key
        self.values[index] = value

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
