from itertools import combinations
from collections import Counter

if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")

for n in range(1,7):
    V=range(n)
    edges=list(combinations(V,2))
    N=1<<len(edges)
    optimum=[2*n]*N
    for tree in combinations(range(len(edges)),n-1):
        parts=list(V)
        d=[0]*n
        for i in tree:
            a,b=edges[i]
            if parts[a]==parts[b]:
                break
            parts=[parts[a] if t==parts[b] else t for t in parts]
            d[a]+=1
            d[b]+=1
        else:
            optimum[sum(1<<i for i in tree)]=max((d[a]+d[b] for a,b in map(edges.__getitem__,tree)),default=0)
    for i in range(len(edges)):
        for s in range(N):
            if s>>i & 1:
                optimum[s]=min(optimum[s],optimum[s^(1<<i)])
    counts=[0]*(n+1)
    sharp=Counter()
    for s,opt in enumerate(optimum):
        if opt==2*n:
            continue
        counts[0]+=1
        adj=[0]*n
        for i,(a,b) in enumerate(edges):
            if s>>i & 1:
                adj[a]|=1<<b
                adj[b]|=1<<a
        for k in range(2,n+1):
            q,r=divmod(n-2,k)
            if r==0 and q>=2:
                sigma=min((sum(bin(adj[v]).count("1") for v in U)
                           for U in combinations(V,k+1)
                           if all(not(adj[a]>>b & 1) for a,b in combinations(U,2))),
                          default=float('inf'))
                # Vertices of the independent part all have the same open neighbourhood.
                joined=any(bin(mask).count('1')==q and count==n-q
                           for mask,count in Counter(adj).items())
                assert (opt>k+2 and sigma>=(k+1)*q)==joined
                if joined:
                    assert sigma==(k+1)*q
                    sharp[k]+=1
            if opt<=k+2:
                continue
            counts[k]+=1
            assert any(sum(bin(adj[v]).count("1") for v in U)<=n-2+(n-2)//k and all(not(adj[a]>>b & 1) for a,b in combinations(U,2)) for U in combinations(V,k+1))
    print(n,counts,dict(sharp))
