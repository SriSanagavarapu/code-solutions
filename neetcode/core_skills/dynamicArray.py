"""
URL: https://neetcode.io/problems/dynamicArray
"""


class DynamicArray:
    
    def __init__(self, capacity: int):
        if capacity>0:
            self.array = [None] * capacity
        else:
            raise Exception("Capacity should be greater than 0.")


    def get(self, i: int) -> int:
        return self.array[i]


    def set(self, i: int, n: int) -> None:
        self.array[i] = n


    def pushback(self, n: int) -> None:
        for i in range(len(self.array)):
            if self.array[i] is None:
                self.array[i]=n
                break
            if (i == len(self.array)-1) and (self.array[len(self.array)-1] is not None):
                initial_length = len(self.array)
                self.resize()
                self.array[initial_length] = n
                break
 


    def popback(self) -> int:
        value = None
        for i in range(len(self.array)):
            if (i+1 == len(self.array)) or (self.array[i+1] is None):
                value = self.array[i]
                self.array[i] = None
                break
        return value 
 

    def resize(self) -> None:
        self.array = self.array + [None] * len(self.array)


    def getSize(self) -> int:
        if self.array[0] is None:
            return 0
        for i in range(len(self.array)-1):
            if self.array[i+1] is None:
                return i+1
        return len(self.array)
        
    
    def getCapacity(self) -> int:
        return len(self.array)
