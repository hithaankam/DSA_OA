def check_pal(p1, p2, s, flag):
    #print(p1, p2, s, flag)
    while p1 < p2:
        if s[p1] == s[p2]:
            p1 += 1
            p2 -= 1
            continue
        if not flag:
            
            skip_r = check_pal(p1, p2 - 1, s, 1)
    
            skip_l = check_pal(p1 + 1, p2, s, 1)

            if skip_l or skip_r:
                return True
            return False
                
        return False
    return True
s = "ebcbbececabbacecbbcbe"
n = len(s)
print(check_pal(0, n - 1, s, 0))