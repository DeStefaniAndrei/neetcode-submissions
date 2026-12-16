'''
integer array

need to form a 2d shape based on height of 2nd tallest number in a pair, and the
index distance between the 2 bars

one way to do this would be by brute force, for each integer, you run min(int1, int2),
and calculate the container size, until you go through all the bars and find the biggest container size

If you have 2 pointers, then you can check the area of L and R, by running a minimum function.
Save the area value. And shift the pointer on the smaller integer value
This is because it's impossible to get a bigger area with that same min value

in case of the 2 bars being equal, moving both. As it's impossible for there to be a bigger area as the l and r pointers get closer



'''


class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l, r = 0, len(heights) - 1

        max_area = 0
        while l < r:

            if heights[l] < heights[r]:
                smallest = heights[l]
                area = smallest * (r-l)
                l += 1
            elif heights[l] > heights[r]:
                smallest = heights[r]
                area = smallest * (r-l)
                r -= 1
            else:
                smallest = heights[l]
                area = smallest * (r-l)
                l += 1
                r -= 1

            if area > max_area:
                max_area = area

        return max_area

            

        