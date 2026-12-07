
class Fibonacci:
    def __init__(self, max_index):
        if not isinstance(max_index, int):
            raise ValueError("max_index must be an integer")

        self.max_index = max_index
