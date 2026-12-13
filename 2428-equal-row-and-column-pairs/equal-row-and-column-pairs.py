class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        row_count={}
        columns={}
        for row in grid:
            key = tuple(row)
            if key not in row_count:
                row_count[key]=1
            else:
                row_count[key]+=1
        for row in grid:
            for i in range (len(row)):
                if i not in columns:
                    columns[i]=[row[i]]
                else:
                    columns[i].append(row[i])
        total=0
        for col in columns.values():
            cols = tuple(col)
            if cols in row_count :
                total +=row_count[cols]
        return total
    