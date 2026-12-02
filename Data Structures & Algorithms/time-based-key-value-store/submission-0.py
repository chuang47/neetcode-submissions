class TimeMap:

    def __init__(self):
        self.time_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_map:
            self.time_map[key] = []
        self.time_map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_map:
            return ""
        pairs = self.time_map[key]
        a, b = 0, len(pairs) - 1
        best = ""
        while a <= b:
            mid = a + (b - a) // 2
            if pairs[mid][0] <= timestamp:
                best = pairs[mid][1]
                a = mid + 1
            else:
                b = mid - 1
        return best
        


