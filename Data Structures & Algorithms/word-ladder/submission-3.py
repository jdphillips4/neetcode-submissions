class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # return min path -> bfs, use pattern for adj list
        
        # edge case
        if endWord not in wordList:
            return 0

        # Build adj list
        adj = collections.defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)): # all words should be len(beginWord)
                pattern = word[:i] + "*" + word[i+ 1:] # replace each char w *
                adj[pattern].append(word)
        
        # BFS
        queue = collections.deque()
        visited = set()
        queue.append(beginWord)
        visited.add(beginWord)
        res = 1 # always has start word

        while queue: 
            for _ in range(len(queue)): 
                word = queue.popleft()
                # check if popped word is endword, solution reached
                if word == endWord:
                    return res
                # explore neighbors: for each pattern for each word
                for i in range(len(word)): 
                    pattern = word[:i] + "*" + word[i+ 1:]
                    for nei in adj[pattern]:
                        if nei not in visited: 
                            queue.append(nei)
                            visited.add(nei)       
            # end of layer
            res += 1
        return 0
        # O(len(word) ^2 * len(wordList)) 