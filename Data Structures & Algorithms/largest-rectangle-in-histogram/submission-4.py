class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = list() # (val, starting index), pop if smaller comes, keep if bigger comes
        max_area = 0
        for i in range(len(heights)):
            new_index = i
            while stack and stack[-1][0] >= heights[i]:
                prev_height, prev_index = stack.pop()
                new_index = prev_index
                max_area = max(max_area, (i - prev_index) * prev_height)
            stack.append((heights[i], new_index))
            max_area = max(max_area, (i - new_index + 1) * heights[i])
        print(stack)
        while stack:
            height, start_index = stack.pop()
            max_area = max(max_area, (len(heights) - 1 - start_index + 1) * height)
        return max_area

        