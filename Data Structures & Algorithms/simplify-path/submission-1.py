class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = list() # keeping track of dir names
        i = 0
        while i < len(path):
            while i < len(path) and path[i] == "/":
                i += 1
            dir_name = ""
            while i < len(path) and path[i] != "/":
                dir_name += path[i]
                i += 1
            if dir_name:
                if dir_name == ".":
                    continue
                elif dir_name == "..":
                    if stack:
                        stack.pop()
                else:
                    stack.append(dir_name)
        print(stack)
        res = ""
        for dir_name in stack:
            res += "/"
            res += dir_name
        if len(res) == 0:
            res = "/"
        return res
                
        