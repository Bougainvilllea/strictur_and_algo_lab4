class HashTable:
    def __init__(self, size=101):
        self.size = size
        self.table = [[] for _ in range(size)]
    
    def _hash(self, key):
        hash_value = 0
        for char in key:
            hash_value = (hash_value * 31 + ord(char)) % self.size
        return hash_value
    
    def put(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
    
    def get(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        
        for k, v in bucket:
            if k == key:
                return v
        return None
    
    def contains(self, key):
        return self.get(key) is not None
    
    def get_and_increment(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, v + 1)
                return v
        
        bucket.append((key, 1))
        return 0


def process_text(text):
    words = text.split()
    result = []
    word_counter = HashTable()
    
    for word in words:
        count = word_counter.get_and_increment(word)
        result.append(str(count + 1)) 
    
    return result


def main():
    text = input().strip()
    result = process_text(text)
    print(' '.join(result))


if __name__ == "__main__":
    main()