from itertools import count


t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    counts = {}
    for x in a:
        if x in counts:
            counts[x]+=1
        else:
            counts[x]=1

    d = sorted(counts.keys())
    m = len(d)
    max_ = 0

    for i in range(m):
        p = d[i]
        curr = counts[p]
        rem = m - 1 - i
        if curr + rem <= max_:
            continue
        for j in range(i + 1, m):
            x = d[j]
            if x % p == 0:
                curr += counts[x]
            else:
                rem -= 1
                if curr + rem <= max_:
                    break
        if curr > max_:
            max_ = curr

    print(n - max_)