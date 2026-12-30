# Written by OpenAI Codex: a separate check of the first diagram (the one in the picture).
# Needs Python 3.10 or newer, without the option -O. It must print: 128 147 21 OK
from collections import Counter, defaultdict
from itertools import combinations
B = [[1,3,7,23,22,30,62,126,122,106,104,105,41,33],
     [1,0,64,72,76,108,110,126,62,30,22,23,7,3],
     [1,17,25,89,93,125,127,126,122,106,104,105,41,33][::-1]]
def rot(x,k):
    return ((x<<k)|(x>>(7-k))) & 127
F = [[rot(x,k) for x in f] for f in B for k in range(7)]
def connected(nodes,edges):
    seen = {next(iter(nodes))}
    for _ in nodes:
        for x,y in edges:
            if x in seen or y in seen: seen.update([x,y])
    return seen == set(nodes)
D,link = {},defaultdict(dict)
for i,f in enumerate(F):
    assert len(f)==len(set(f))==14
    w = [x^y for x,y in zip(f,f[1:]+f[:1])]
    assert Counter(w)==Counter({1<<k:2 for k in range(7)})
    for j,x in enumerate(f):
        p,y = f[j-1],f[(j+1)%14]
        assert (x,y) not in D and p not in link[x]
        D[x,y]=i
        link[x][p]=y
        for t in range(2,13):
            assert (x^f[(j+t)%14]).bit_count()!=1
            L,R = w[j:]+w[:j], t
            assert len(set(L[:R])&set(L[R:]))!=1
assert set(link)==set(range(128))
assert all((y,x) in D and D[y,x]!=i for (x,y),i in D.items())
assert connected(link,D) and len(link)-len(D)//2+len(F)==2
for s in link.values():
    assert set(s)==set(s.values()) and connected(s,s.items())
for k in range(7):
    edges=[(i,D[y,x]) for (x,y),i in D.items() if x<y and x^y==1<<k]
    assert Counter(v for e in edges for v in e)==Counter({v:2 for v in range(21)})
    assert connected(range(21),edges)
    for bit in (0,1):
        U={v for v in link if (v>>k)&1==bit}
        assert connected(U,[(x,y) for x,y in D if x in U and y in U])
print(len(link),len(D)//2,len(F),"OK")
