class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap:
            self.timemap[key] = []
        self.timemap[key].append((timestamp,value))
        
    def get(self, key: str, timestamp: int) -> str:
        searchlist = self.timemap.get(key,[])
        #[(1,h)(2,s),(4,d)]
        left = 0
        right = len(searchlist) - 1
        best = ""
        
        while left<=right:
            mid = (left + right)//2
            midtime,value = searchlist[mid]
            if midtime<=timestamp:
                best = value
                left = mid+1
            else:
                right = mid - 1

        return best
        
