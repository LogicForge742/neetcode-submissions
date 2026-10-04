class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        previous = {}# value:  index

        for i ,num  in enumerate(nums):
            needed = target- num

            if needed in previous:
                return[previous[needed],i]

            previous[num] = i





        