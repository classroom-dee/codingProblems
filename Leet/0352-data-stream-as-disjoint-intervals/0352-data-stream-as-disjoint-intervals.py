class SummaryRanges:

    def __init__(self):
        self.stream = None
        self.result = []

    def addNum(self, value: int) -> None:
        if self.stream is None:
            self.stream = Data(value)
        else:
            self.insert(self.stream, Data(value))

    def insert(self, root: "Data", node: "Data"):
        if root.value > node.value and root.left is not None:
            self.insert(root.left, node)
        elif root.value > node.value and root.left is None:
            root.left = node
        elif root.value < node.value and root.right is not None:
            self.insert(root.right, node)
        elif root.value < node.value and root.right is None:
            root.right = node
    
    def in_order(self, root, prev, start):
        if root.left is not None:
            prev, start = self.in_order(root.left, prev, start)

        if prev is not None and prev.value + 1 != root.value:
            self.result.append([start.value, prev.value])
            start = root
        elif prev is None:
            start = root

        if root.right is not None:
            return self.in_order(root.right, root, start)
        return root, start

    def getIntervals(self) -> list[list[int]]:
        if self.stream is None:
            return []
        self.result = [] # reset
        res = self.in_order(self.stream, None, self.stream)
        self.result.append([res[1].value, res[0].value])
        return self.result

class Data:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()