class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity
        self.count = 0

    def get(self, key: int) -> int:
        if key in self.cache:
            self.put(key, self.cache[key])
            return self.cache[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.pop(key)
        elif self.count == self.cap:
            self.cache.pop(next(iter(self.cache)))
        else:
            self.count += 1
        
        self.cache[key] = value
        
        
