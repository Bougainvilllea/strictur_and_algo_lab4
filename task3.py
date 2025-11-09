class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class UnorderedList:
    def __init__(self):
        self.head = None

    def add(self, key, value):
        new_node = Node(key, value)
        new_node.next = self.head
        self.head = new_node

    def search(self, key):
        current = self.head
        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def remove(self, key):
        current = self.head
        previous = None
        while current:
            if current.key == key:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                return True
            previous = current
            current = current.next
        return False

class HashTable:
    def __init__(self, size=11):
        self.size = size
        self.slots = [UnorderedList() for _ in range(size)]
        self.count = 0

    def hash_function(self, key, size):
        if isinstance(key, str):
            hash_val = 0
            for char in key:
                hash_val = (hash_val * 31 + ord(char)) % size
            return hash_val
        return key % size

    def put(self, key, data):
        if self.count / self.size > 0.7:
            new_size = self._next_prime(self.size * 2)
            self._resize(new_size)
        
        hash_value = self.hash_function(key, self.size)
        slot = self.slots[hash_value]
        
        current = slot.head
        while current:
            if current.key == key:
                current.value = data
                return
            current = current.next
        
        slot.add(key, data)
        self.count += 1

    def get(self, key):
        hash_value = self.hash_function(key, self.size)
        return self.slots[hash_value].search(key)

    def __len__(self):
        return self.count

    def __contains__(self, key):
        return self.get(key) is not None

    def __delitem__(self, key):
        hash_value = self.hash_function(key, self.size)
        if self.slots[hash_value].remove(key):
            self.count -= 1
            if self.count / self.size < 0.2 and self.size > 11:
                new_size = self._next_prime(self.size // 2)
                self._resize(new_size)
        else:
            raise KeyError(f"Key {key} not found")

    def _resize(self, new_size):
        old_slots = self.slots
        self.size = new_size
        self.slots = [UnorderedList() for _ in range(new_size)]
        self.count = 0
        
        for slot in old_slots:
            current = slot.head
            while current:
                self.put(current.key, current.value)
                current = current.next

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
        if n <= 2:
            return 2
        if n % 2 == 0:
            n += 1
        while not self._is_prime(n):
            n += 2
        return n

    def __setitem__(self, key, value):
        self.put(key, value)
    
    def __getitem__(self, key):
        result = self.get(key)
        if result is None:
            raise KeyError(f"Key {key} not found")
        return result


if __name__ == "__main__":
    h = HashTable()
    
    # Тест со строками
    h["apple"] = "fruit"
    h["banana"] = "yellow"
    h["car"] = "vehicle"
    h["dog"] = "animal"
    
    print(f"Размер: {len(h)}")
    print(f"Есть ключ 'apple': {'apple' in h}")
    print(f"Значение ключа 'apple': {h['apple']}")
    
    # Тест с числами (обратная совместимость)
    h[5] = "five"
    h[10] = "ten"
    
    print(f"Есть ключ 5: {5 in h}")
    print(f"Значение ключа 5: {h[5]}")
    
    del h["apple"]
    print(f"Размер после удаления: {len(h)}")
    print(f"Есть ключ 'apple' после удаления: {'apple' in h}")