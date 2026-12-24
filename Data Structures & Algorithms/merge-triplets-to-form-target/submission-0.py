class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # max of each element of 2 triplets to get target
        # could sort by first element then look for other two in any below it
        # any triplet with value greater then target immediately fails
        # oh can do it with any amount not just 2
        # so just look for target values in each position and then others must be below it
        # filter out any values greater than target at that postition

        good = set() # store index if there is a possibility
        for t in triplets: 
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue # skip if any too big
            for i, v in enumerate(t):
                if v == target[i]:
                    good.add(i)
        return len(good) == 3
        # O(n) filter anuy values greater, store good indices in set