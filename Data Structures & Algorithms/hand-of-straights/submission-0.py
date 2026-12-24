class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # hand[i] value on card, want groups to be straights
        # sort is nlogn, n greedy?
        # minimum value can only have 1 group (2 above it)
        
        # hashmap value, count
        # also check input array divisible by groupSize
        # add keys to minHeap
        if len(hand) % groupSize != 0:
            return False
        counts = {} # card: count
        for card in hand:
            counts[card] = counts.get(card, 0) + 1
        
        minHeap = list(counts.keys()) # counts.keys() gives keys
        heapq.heapify(minHeap)
        while minHeap:
            # get minHeap[0], see if next groupSize conscecutive elements exist
            # check exists, decrement counts, if theyre 0 and not top of heap return False, then can pop if 0
            smallest = minHeap[0]
            for i in range(smallest, smallest + groupSize):
                if i not in counts:
                    return False
                counts[i] -= 1
                if counts[i] == 0:
                    if i != minHeap[0]:
                        return False
                    heapq.heappop(minHeap)
        return True
        # O(nlogn)

