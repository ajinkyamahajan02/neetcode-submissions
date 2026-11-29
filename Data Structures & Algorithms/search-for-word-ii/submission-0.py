class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

    def addword(self, word):
        curr = self
        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            curr = curr.children[w]
        curr.is_end = True 

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.addword(word)

        ROWS = len(board)
        COLS = len(board[0])
        visited = set()
        res = set()

        def dfs(r, c, node, word):
            if (r < 0 or 
                c < 0 or
                r >= ROWS or
                c >= COLS or
                (r,c) in visited or
                board[r][c] not in node.children):
                return 
            
            visited.add((r,c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.is_end:
                res.add(word)

            dfs(r+1, c, node, word)
            dfs(r-1, c, node, word)
            dfs(r, c+1, node, word)
            dfs(r, c-1, node, word)

            visited.remove((r,c))

        for i in range(ROWS):
            for j in range(COLS):
                dfs(i,j, root, "")
        return list(res)


        

        
        