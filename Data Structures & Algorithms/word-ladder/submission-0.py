class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # transform beginWord if exactly one opsition in words have diff character
        # return min num words within transformation sequence

        # Can you go backwards in list? 

        # could start at begin, look for all words could go to that diff 1 char, etc. 
        # could also start at end and see if these paths connect in middle somehow to reduce time

        # this is a graph problem, how to make it 2D?

        # yes the graph is the adjacency list right intuition, bfs
        # adj list, visited set, 
        
        # adj list of words in wordList that diff by 1 char
        # n^2 * m to build adjlist, but len(list) <= 5000 while 
        # len(word) <= 10, so better to do nm^2
        # but bfs is still n^2 *m

        if endWord not in wordList:
            return 0
        # {pattern: list of words} i.e {*ot: hot, dot, lot}
        adj = collections.defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1:] # replace j w *
                adj[pattern].append(word)
        
        # BFS
        visited = set()
        queue = deque()
        queue.append(beginWord)
        visited.add(word)
        res = 1

        while queue:
            # track layer for length
            for _ in range(len(queue)): 
                word = queue.popleft()
                if word == endWord:
                    return res
                # add adjacent nodes to queue
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1:]
                    for nei in adj[pattern]:
                        if nei not in visited:
                            queue.append(nei)
                            visited.add(nei)
            
            res += 1
        
        # Didn't find endword
        return 0
        
        # O(m^2 *n) both
        # keys: build adj list w pattern, layer bfs
