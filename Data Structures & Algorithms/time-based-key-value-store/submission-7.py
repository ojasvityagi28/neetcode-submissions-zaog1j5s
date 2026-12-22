class TimeMap:

    def __init__(self):
        self.time_store = {}
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_store:
            self.time_store[key] = []
        self.time_store[key].append([value, timestamp])
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_store:
            return ""
        l = 0
        r = len(self.time_store[key]) - 1
        res = ""

        while l <= r:
            mid = (l + r)//2
            value = self.time_store[key][mid][0]
            time = self.time_store[key][mid][1]

            if time == timestamp:
                return value
            elif time < timestamp:
                l = mid + 1
                res = value
            elif time > timestamp:
                r = mid - 1
        return res
        
