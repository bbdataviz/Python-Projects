# ord() = The ord() function returns the number representing the unicode code of a specified character
# discard() method removes the specified item from the set

class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, key):
        hash_key = 0
        for char in key:
            hash_key += ord(char)
        return hash_key

    def add(self, key, value):
        hash_key = self.hash(key)
        if hash_key in self.collection:
            self.collection[hash_key][key] = value
            print('Already')
        else:
            self.collection[hash_key] = {key: value}
            print('First')
        return self.collection

    def remove(self, key):
        hash_key = self.hash(key)
        try:
            self.collection[hash_key].pop(key)
            #del self.collection[hash_key][key]
            return self.collection
        except: 
            return self.collection
    
    def lookup(self, key):
        hash_key = self.hash(key)
        try:
            return self.collection[hash_key][key]
        except: 
            return None


print(HashTable().hash('golf'))
hashy = HashTable()
hashy.add('golf', 'sport')
print(hashy.add('dear', 'friend'))
print(hashy.add('read', 'book'))
print(hashy.remove('golf'))
hashy.add('golf', 'sport')
hashy.add('fcc', 'coding')
print(hashy.lookup('golf'))
print(hashy.lookup('cfc'))
hashy.add('cfc', 'chemical')
print(hashy.add('rose', 'flower'))