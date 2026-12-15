'''
matrix sorted

m rows and n columns

find midpoint of rows.

Then find column midpoint

for the row, need to find the row with value [0] smaller than target, where [row+1][0] is bigger than target

check the middle row, create r and l pointers, compare value, if it's smaller than l,
binary search on smaller rows
if it's bigger than l, binary search on bigger rows
if it's in between, binary search on middle row

'''


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        l_m, r_m = 0, len(matrix) - 1



        while l_m <= r_m:
            midpoint_m = (l_m + r_m)//2

            row_to_check = matrix[midpoint_m]
            row_l = row_to_check[0]
            row_r = row_to_check[len(row_to_check)-1]

            print(row_l)
            print(row_r)

            if target < row_l:
                r_m = midpoint_m - 1

            elif target > row_r:
                l_m = midpoint_m + 1

            else:
                columns = row_to_check

                print(columns)
                l_columns, r_columns = 0, len(columns) - 1
                while l_columns <= r_columns:
                    columns_midpoint = (l_columns+r_columns)//2

                    if target > columns[columns_midpoint]:
                        l_columns = columns_midpoint + 1
                    
                    elif target < columns[columns_midpoint]:
                        r_columns = columns_midpoint - 1

                    else:
                        return True
                return False

        return False


        

