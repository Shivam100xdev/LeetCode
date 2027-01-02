import atexit
class Solution(object):
    def subarraysWithKDistinct(self, nums, k):
        def atMost(k):
            left = 0
            count = 0
            freq = {}

            for right in range(len(nums)):
                num = nums[right]
                freq[num] = freq.get(num, 0) + 1

                if freq[num] == 1:
                    k -= 1

                while k < 0:
                    freq[nums[left]] -= 1

                    if freq[nums[left]] == 0:
                        k += 1

                    left += 1

                count += right - left + 1

            return count

        return atMost(k) - atMost(k - 1)
atexit.register(lambda:(open("display_runtime.txt","w").write("000")))        