class TimeMap:

    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hashmap:
            self.hashmap[key] = [(timestamp, value)]
        else:
            self.hashmap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        else:
            li = 0
            ri = len(self.hashmap[key]) - 1
            retval = ""
            while li <= ri:
                mi = (li + ri) // 2
                if timestamp == self.hashmap[key][mi][0]:
                    return self.hashmap[key][mi][1]
                elif timestamp < self.hashmap[key][mi][0]:
                    ri = mi - 1
                elif timestamp > self.hashmap[key][mi][0]:
                    retval = self.hashmap[key][mi][1]
                    li = mi + 1 
            return retval
                    