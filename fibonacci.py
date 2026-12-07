
"""Provide an iterable Fibonacci series."""

class Fibonacci:
    """Generate Fibonacci numbers from index zero to max_index."""

    def __init__(self, max_index):
        """Initialize the Fibonacci iterator."""
        if type(max_index) is not int: # pylint: disable=unidiomatic-typecheck
            raise ValueError("max_index must be an integer")

        self.max_index = max_index
        self.index = 0
        self.previous = 0
        self.current = 1

    def __iter__(self):
        """Return the iterator itself."""
        return self

    def __next__(self):
        """Return the next Fibonacci number or stop iteration."""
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
        self.index += 1
        return result
