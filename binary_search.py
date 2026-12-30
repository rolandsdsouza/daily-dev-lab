"""Find the first occurrence of a value in an ascending sequence."""


def binary_search(values, target):
    """Return the leftmost matching index, or None if the target is absent."""
    low, high = 0, len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] < target:
            low = mid + 1
        else:
            # Keep mid as a possible answer while looking for an earlier match.
            high = mid

    if low < len(values) and values[low] == target:
        return low
    return None


if __name__ == "__main__":
    numbers = [2, 4, 4, 4, 9]
    for value in (4, 7):
        print(f"Search for {value} in {numbers} -> {binary_search(numbers, value)}")
