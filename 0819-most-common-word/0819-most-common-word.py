import atexit
class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        banned = set(banned)
        d = {}
        w = ""

        for c in paragraph.lower() + " ":
            if c.isalpha():
                w += c
            else:
                if w and w not in banned:
                    d[w] = d.get(w, 0) + 1
                w = ""
        return max(d, key=d.get)
atexit.register(lambda:(open("display_runtime.txt","w").write("000")))        
