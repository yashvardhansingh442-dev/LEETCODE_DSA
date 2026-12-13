class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        current_end = 0   # farthest index reachable with `jumps` jumps
        farthest = 0      # farthest index reachable with `jumps + 1` jumps

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == current_end:      # must jump to go further
                jumps += 1
                current_end = farthest
                if current_end >= len(nums) - 1:
                    break
        return jumps
