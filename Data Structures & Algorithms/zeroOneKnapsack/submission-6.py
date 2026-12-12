class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        dpmatrix = [[0 for _ in range(1 + capacity)] for _ in range(len(weight))]

        # populate first row...
        for colidx in range(len(dpmatrix[0])):
            if colidx >= weight[0]:
                dpmatrix[0][colidx] = profit[0]

        for rowidx in range(1, len(dpmatrix)):
            item_p = profit[rowidx]
            item_wt = weight[rowidx]
            for colidx in range(len(dpmatrix[rowidx])):
                if item_wt > colidx:
                    dpmatrix[rowidx][colidx] = dpmatrix[rowidx - 1][colidx]
                else:
                    dpmatrix[rowidx][colidx] = max(
                        item_p + dpmatrix[rowidx - 1][colidx - item_wt],
                        dpmatrix[rowidx - 1][colidx]
                    )
        return dpmatrix[-1][-1]
    
    # return the list of items...(just return the item indices..)
    def get_item_list(self, dpmatrix, weight):
        items_selected = []
        rowidx = len(dpmatrix) - 1
        colidx = len(dpmatrix[0]) - 1

        while rowidx > 0:
            if dpmatrix[rowidx][colidx] == dpmatrix[rowidx - 1][colidx]:
                rowidx = rowidx - 1
            else:
                items_selected.append(rowidx)
                colidx = colidx - weight[rowidx]
                rowidx = rowidx - 1
        
        if dpmatrix[0][colidx] > 0:
            items_selected.append(0)
        
        return items_selected
