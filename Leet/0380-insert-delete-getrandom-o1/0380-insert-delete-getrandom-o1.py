from random import randint

class RandomizedSet:

    def __init__(self):
        self.lookup = {}
        self.stack = []

    def insert(self, val: int) -> bool:
        if val in self.lookup:
            return False
        else:
            self.stack.append(val)
            self.lookup[val] = len(self.stack) - 1
            return True

    def remove(self, val: int) -> bool:
        if val in self.lookup:
            idx = self.lookup.pop(val)
            if not val == self.stack[-1]:
                current_last = self.stack[-1]
                self.stack[idx] = current_last
                self.lookup[current_last] = idx
            self.stack.pop()
            return True
        else:
            return False

    def getRandom(self) -> int:
        return self.stack[randint(0, len(self.stack)-1)]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()