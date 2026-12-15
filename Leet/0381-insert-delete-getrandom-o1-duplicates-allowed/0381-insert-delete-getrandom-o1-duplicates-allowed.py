from random import choice
class RandomizedCollection:

    def __init__(self):
        self.dic = {}
        self.arr = []

    def insert(self, val: int) -> bool:
        exists = bool(self.dic.get(val))

        if not exists:
            self.dic[val] = set()
        self.arr.append(val)
        self.dic[val].add(len(self.arr) - 1)

        return not exists

    def remove(self, val: int) -> bool:
        exists = bool(self.dic.get(val))

        if exists:
            target_idx = self.dic[val].pop()
            last_val = self.arr[-1]
            last_val_idx = len(self.arr) - 1
            
            if target_idx != last_val_idx:
                self.dic[last_val].remove(last_val_idx)
                self.dic[last_val].add(target_idx)
                self.arr[target_idx] = last_val
            self.arr.pop()
        
        return exists

    def getRandom(self) -> int:
        return choice(self.arr)


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()