
class Fibonacci:
    def __init__(self, max_index):
        if not isinstance(max_index, int):
            raise ValueError("max_index must be an integer")

        self.max_index = max_index
        self.index = 0
        self.previous = 0
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index > self.max_index:
            raise StopIteration

        if self.index == 0:
            result = 0
        else:
            result = self.current
            self.previous, self.current = (
                self.current,
                self.previous + self.current
            )
        self.index +=1
        return result


