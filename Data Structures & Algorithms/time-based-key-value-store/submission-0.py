class TimeMap:

    def __init__(self):
        self.mapping = {} # [value, timestamp]
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.mapping:
            self.mapping[key] = []

        self.mapping[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        store = self.mapping.get(key, [])

        l = 0
        r = len(store) - 1
        value = ""

        while l<=r:
            m = (l + r) // 2
            if store[m][1] == timestamp:
                value = store[m][0]
                break
            elif store[m][1] > timestamp:
                r = m - 1
            else:
                value = store[m][0]
                l = m + 1

        return value
                

        
