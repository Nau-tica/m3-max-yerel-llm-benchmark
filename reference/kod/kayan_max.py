from collections import deque
def sliding_max(nums, k):
    if k < 1 or k > len(nums):
        raise ValueError(k)
    q = deque(); out = []
    for i, x in enumerate(nums):
        while q and nums[q[-1]] <= x:
            q.pop()
        q.append(i)
        if q[0] <= i - k:
            q.popleft()
        if i >= k - 1:
            out.append(nums[q[0]])
    return out
