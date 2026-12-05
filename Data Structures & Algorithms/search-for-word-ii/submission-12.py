class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = True 

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()

        node = TrieNode()

        for w in words:
            node.addWord(w)

        def dfs(r, c, node, word):
            if (r<0 or c<0 or r>=ROWS or c>=COLS or (r,c) in visit or board[r][c] not in node.children):
                return

            word += board[r][c]
            node = node.children[board[r][c]]
            if (node.word):
                res.add(word)
                
            visit.add((r,c))
            dfs(r+1, c, node, word)
            dfs(r-1, c, node, word)
            dfs(r, c+1, node, word)
            dfs(r, c-1, node, word)

            visit.remove((r,c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, node, "")
        return list(res)