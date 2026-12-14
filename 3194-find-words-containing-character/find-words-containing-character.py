class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        con=[]

        for i in range(len(words)):
            if x in words[i]:
                con.append(i)

        return con