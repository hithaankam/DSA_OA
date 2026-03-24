def solve(A, X, Y):
    l, r = 0, len(A) - 1
    def helper(l, r, base):
        if l > r:
            return 0
        min_val = min(A[l:r + 1])
        #op1
        cost = (min_val - base) * X
        i = l
        
        while i <= r:
            while i <= r and A[i] == min_val:
                i += 1
            j = i 
            while j <= r and A[j] > min_val:
                j += 1
            cost += helper(i, j - 1, min_val)
            i = j

        return min(cost, (r - l + 1) * Y)
    return helper(l, r, 0)