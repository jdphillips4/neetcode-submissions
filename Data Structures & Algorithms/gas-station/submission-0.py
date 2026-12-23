class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # gas is gas at station, cost is how much needed to get to next
        # need gas >= cost
        # can start at beginning and if it fails rest it and keep moving
        # gas - cost = amount leftover after moving to next i
        # sum(gas) >= sum(cost)
        # n^2 BF, O(n) Greedy
        # had write intuition just needed to think of diff array not needed actually
        # and verifiying solution exists to start w sum comparison:

        if sum(gas) < sum(cost):
            return -1
        
        currSum = 0
        start = 0
        for i in range(len(gas)):
            currSum += (gas[i] - cost[i])
            if currSum < 0:
                currSum = 0
                # how to know where solution is?
                start = i + 1 # position after last impossible position
        return start



