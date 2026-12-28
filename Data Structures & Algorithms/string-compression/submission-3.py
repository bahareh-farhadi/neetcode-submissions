class Solution:
    def compress(self, chars: List[str]) -> int:
        read = 0
        write = 0
        curr_count = 0
        while read < len(chars):
            if read == 0:
                curr_count = 1
            else:
                if chars[read] == chars[read - 1]:
                    curr_count += 1
                else:
                    chars[write] = chars[read - 1]
                    write += 1
                    if curr_count > 1:
                        curr_count_str = str(curr_count)
                        for i in range(len(curr_count_str)):
                            chars[write] = curr_count_str[i]
                            write += 1
                    curr_count = 1
            read += 1
            
        chars[write] = chars[read - 1]
        write += 1
        if curr_count > 1:
            curr_count_str = str(curr_count)
            for i in range(len(curr_count_str)):
                chars[write] = curr_count_str[i]
                write += 1
        print(chars)
        return write


        