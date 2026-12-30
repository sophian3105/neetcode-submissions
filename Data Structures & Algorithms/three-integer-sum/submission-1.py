class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sort = sorted(nums)
        seen_triplets = set()
        i = 0
        output = []

        for i in range(len(sort)):
            fixed = sort[i]
            target = 0-fixed
            values = set()
            for j in range(i+1, len(sort)):
                if target-sort[j] not in values:
                    values.add(sort[j])  
                else:
                    triplet = (fixed, target - sort[j], sort[j])
                    if triplet not in seen_triplets:
                        seen_triplets.add(triplet)
                        temp = []
                        temp.append(sort[i])
                        temp.append(sort[j])
                        temp.append(target-sort[j])
                        output.append(temp)
        return output

