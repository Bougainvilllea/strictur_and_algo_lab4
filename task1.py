class HashTable:
    def __init__(self, size=11):
        self.size = size
        self.slots = [None] * size
        self.data = [None] * size
        self.count = 0
        self.DELETED = object()  

    def hash_function(self, key, size):
        return key % size

    def rehash(self, old_hash, size, i=1):
        return (old_hash + i * i) % size  

    def put(self, key, data):
        if self.count / self.size > 0.7:
            self._resize(self._next_prime(self.size * 2))
        
        hash_value = self.hash_function(key, self.size)
        i = 0
        
        while i < self.size:  
            current_pos = self.rehash(hash_value, self.size, i)
            
            if self.slots[current_pos] is None or self.slots[current_pos] is self.DELETED:
                if self.slots[current_pos] is None:
                    self.count += 1
                self.slots[current_pos] = key
                self.data[current_pos] = data
                return
            elif self.slots[current_pos] == key:
                self.data[current_pos] = data
                return
            i += 1

    def get(self, key):
        start_slot = self.hash_function(key, self.size)
        i = 0
        
        while i < self.size: 
            current_pos = self.rehash(start_slot, self.size, i)
            
            if self.slots[current_pos] is None:
                return None
            elif self.slots[current_pos] == key:
                return self.data[current_pos]
            i += 1
        
        return None

    def __len__(self):
        return self.count

    def __contains__(self, key):
        return self.get(key) is not None

    def __delitem__(self, key):
        start_slot = self.hash_function(key, self.size)
        i = 0
        
        while i < self.size:  
            current_pos = self.rehash(start_slot, self.size, i)
            
            if self.slots[current_pos] is None:
                raise KeyError(f"Key {key} not found")
            elif self.slots[current_pos] == key:
                self.slots[current_pos] = self.DELETED  
                self.data[current_pos] = None
                self.count -= 1
                
                if self.count / self.size < 0.2 and self.size > 11:
                    self._resize(self._next_prime(self.size // 2))
                return
            i += 1
        
        raise KeyError(f"Key {key} not found")

    def _resize(self, new_size):
        old_slots = self.slots
        old_data = self.data
        old_count = self.count
        
        self.size = new_size
        self.slots = [None] * new_size
        self.data = [None] * new_size
        self.count = 0
        
        for i in range(len(old_slots)):
            if old_slots[i] is not None and old_slots[i] is not self.DELETED:
                self.put(old_slots[i], old_data[i])

    def _is_prime(self, n):
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True
    
    def _next_prime(self, n):
        while True:
            if self._is_prime(n):
                return n
            n += 1

    def _find_prime(self, n):
        return self._next_prime(n)

    def __setitem__(self, key, value):
        self.put(key, value)
    
    def __getitem__(self, key):
        return self.get(key)


# Тест
if __name__ == "__main__":
    h = HashTable()
    
    # Добавляем элементы
    for i in range(10):
        h[i] = f"value{i}"
    
    print(f"Размер: {len(h)}")
    print(f"Есть ключ 5: {5 in h}")
    print(f"Значение ключа 5: {h[5]}")
    
    # Удаляем
    del h[5]
    print(f"Размер после удаления: {len(h)}")
    print(f"Есть ключ 5 после удаления: {5 in h}")