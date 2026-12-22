# Two Sum with a Python dictionary

Find two distinct indices whose values add up to a target. Return `None` if no pair exists.

```python
def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], i]
        seen[value] = i
    return None


assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 3], 6) == [0, 1]
assert two_sum([-4, 2, 7], 3) == [0, 2]
assert two_sum([3], 6) is None
```

Look up the complement **before** storing the current index. For `[3, 3]` and target `6`, the first iteration stores index 0. The second finds it and returns `[0, 1]`. A single 3 cannot pair with itself.

Average time is O(n). The dictionary uses O(n) extra space in the worst case.
