class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += str(len(string))
            res += "#"
            res += string
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = list()
        i = 0
        count = ""
        while i < len(s):
            if s[i].isdigit():
                count += s[i]
                i += 1
            elif s[i] == "#":
                print(f"count is {count}")
                if i + int(count) < len(s):
                    word = s[i + 1 : i + int(count) + 1]
                    res.append(word)
                i = i + int(count) + 1
                count = ""
        return res

            
