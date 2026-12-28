"""Small exact examples from the guide. Python 3.10+, standard library.
Run from the repository root with  python -I -B -S checks/examples.py
These tests check examples. The analytical arguments are in the papers.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

def pivot_tape():
    # Three equal diagonal entries. The input has entries 2/3 off the
    # diagonal before trace normalization, only in the first 2-by-2 block.
    # The pivoted matrix is left at scale three, which cancels in the ratio.
    a = [[F(1), F(2,3), 0], [F(2,3), F(1), 0], [0, 0, F(1)]]
    def visit(x, k):
        tr = sum(x[i][i] for i in range(3))
        if not k or not tr: return tr
        total = F(0)
        for p in range(3):
            if x[p][p] == 0: continue
            t = [[x[i][j]-F(x[i][p]*x[p][j], x[p][p]) for j in range(3)]
                 for i in range(3)]
            total += F(x[p][p], tr)*visit(t, k-1)
        return total
    assert visit(a,1) == F(46,27)
    best = F(5,9)
    # After either member of the pair, the two remaining masses are 5/9 and 1.
    both = F(2,3) * F(5,14)
    assert both == F(5,21)
    assert visit(a,2)==both+(1-both)*best==F(125,189)
    assert best < 2*F(1,3) < 1
    print('Three-row PSD example, after two pivots:', visit(a,2))

def resolved_columns():
    # In this equicorrelation example all two-column subsets tie.
    # Use diag 1 and off-diagonal 1/2, with spectrum 2, 1/2, 1/2.
    # Residual is 1 - [1/2,1/2] inv([[1,.5],[.5,1]]) [1/2,1/2]^T.
    residual = 1-F(1,2) * F(2,3)
    assert residual == F(2,3)
    # For rank-one all-ones input one column determines every entry.
    for w in product((-1,1),repeat=3):
        x = [[F(w[i]*w[j],3) for j in range(3)] for i in range(3)]
        for p in range(3):
            assert all(x[i][p]*x[p][j]/x[p][p] == x[i][j] for i,j in product(range(3),repeat=2))
    print('Equal off-diagonal example, best trace after two columns:',residual)
    print('Rank-one sign references recovered from every positive column.')

def support():
    # Seven active axes, five inactive axes. This uses the lower estimate in
    # the query manuscript, not its separate upper-bound interval certificate.
    x = F(71,20)
    assert F(87,10)**2/6 > x*x
    assert sum(x**j / factorial(j) for j in range(9)) > 34
    lower = F(34**2-1, 4*(22*34+34**2+1))
    assert lower == F(1155,7620) > F(15,100)
    # Verify the scale cancellation even with signed coefficients, a zero
    # denominator and a negative denominator. All quantities are rational.
    def decode(v):
        a,b = v
        n,d = a-2*b, 3*a-b
        return min(F(1),max(F(0), n/d)) if d>0 else F(0)
    runs=0
    for i,j,h in product(range(1,13),repeat=3):
        z=(F(i),F(j))
        assert decode(z)==decode(tuple(u/F(i) for u in z))==decode(tuple(u*h for u in z))
        runs+=1
    print('Seven-axis linear error exceeds',lower,'> 3/20. Scale checks:',runs)

def graph():
    # Vertex order in the ten-vertex graph is A0 A1 B0 B1 z00 z01 z10 c zb za.
    # The last two vertices are universal in the enlarged graph.
    edges={(a,b) for a in (0,1) for b in (2,3)}
    edges.update([(1,7),(3,7)])
    for tip,s,t in [(4,0,2),(5,0,3),(6,1,2),(8,3,7),(9,1,7)]:
        edges.update([(s,tip),(t,tip)])
    assert len(edges)==16
    edges.update((i,10) for i in range(10))
    edges.update((i,11) for i in range(11))
    def bipartite(S):
        S=set(S)
        sign={}
        for x in S:
            if x in sign:continue
            sign[x]=1
            stack=[x]
            while stack:
                u=stack.pop()
                for v in S:
                    if (min(u,v),max(u,v)) not in edges:continue
                    if v in sign:
                        if sign[v]==sign[u]:return False
                    else:
                        sign[v]=-sign[u]
                        stack.append(v)
        return True
    for n in (10,12):
        alpha=max(j for j in range(n+1) for S in combinations(range(n),j) if bipartite(S))
        assert alpha==7
    def plus(*v):return tuple(map(sum,zip(*v)))
    def scale(a,v):return tuple(a*x for x in v)
    def turn(v):return (-v[1],v[0],-v[3],v[2])
    def inner(x,y):return sum(a*b for a,b in zip(x,y))
    c,s=F(2623,2785),F(936,2785)
    assert c*c+s*s==1
    a0,a1=(1,0,0,0),(c*c-s*s,2*c*s,0,0)
    b0,b1=(0,0,c,s),(0,0,c,-s)
    def tip(a,b):return plus(turn(a),turn(b))
    v=plus(scale(-7,turn(a1)),scale(7,turn(b1)))
    rays=[a0,a1,b0,b1,tip(a0,b0),tip(a0,b1),tip(a1,b0),tip(a1,b1),
          plus(scale(15,a1),v),plus(scale(15,b1),v)]
    vectors=[tuple(z)+(0,0) for z in rays]+[(0,0,0,0,1,0),(0,0,0,0,0,1)]
    assert all(inner(vectors[i],vectors[j])==0 for i,j in edges)
    def captured(v):
        x,y,z,w,_,_=v
        return F((x+z)**2+(y+w)**2,2*inner(v,v))
    delta=sum(map(captured,vectors))-7
    assert delta==F(29159056934,410420645875)
    error=F(10,12)
    false_limit=2*(1-F(7,12))
    actual_upper=2*(1-(7+delta)/12)
    assert actual_upper<error==false_limit
    assert error-actual_upper==delta/6
    print('12 coordinates, 37 zero pairs, maximum bipartite size',alpha)
    print('Excess over twice the true tail is at least',delta/6)

def further_examples():
    x=sum(F(5**j,factorial(j)) for j in range(10))
    assert x>120
    assert F(5)**2+F(7)**2 <= F(87,10)**2 and 12*F(5,2)**2 <= F(87,10)**2
    assert (F(4,5)-F(1,7))/4>F(3,20) and (F(4,5)-F(1,12))/4>F(3,20)
    weights=(3,1,1,3)
    def proper(b):return all(a*c==0 for a,c in zip(b,b[1:]))
    paths=[u for u in product((0,1),repeat=4) if proper(u)]
    weight=lambda u:sum(a*b for a,b in zip(weights,u))
    assert max(map(weight,paths))==6
    assert max(weight(u) for u in paths if proper(tuple(1-v for v in u)))==4
    G=9
    assert F(G-1,2*(G+1))==F(2,5) and F(4*G,(1+G)**2)==F(9,25)
    # Root on axis one, first neighbor on axis two. A tree alternates axes.
    for n in range(2,11):
        rows=set()
        for rest in product((-1,1),repeat=n-2):
            z=(1,1)+rest
            rows.add(tuple(z[i]*z[j] if (i-j)%2==0 else 0 for i,j in combinations(range(n),2)))
        assert len(rows)==2**(n-2)
    print('Subset witnesses, path weights, calibration and real tree examples verified.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O to enable exact checks.')
    pivot_tape()
    resolved_columns()
    support()
    graph()
    further_examples()
    # Order 12, rank 5, two columns and positive known diagonal.
    from math import comb
    b=comb(12-2,2)
    assert b==45 and b-comb(12-5,2)==24
    assert [1-max(g*comb(5,2),comb(4,2))/F(comb(12,2)) for g in (F(1,2),F(1))]==[F(10,11),F(28,33)]
    assert F(1,2)*F(2,5)==F(1,5) and F(1,2)*F(1,2)==F(1,4)
    for d in range(2,16):
        for k in range(1,d):
            seq=[int(min(i,d-k)<=j<min(i,d-k)+k) for i in range(d) for j in range(d)]
            assert sum(seq)==d*k and all(seq[j*(d+1)] for j in range(d))
            assert all(k-1<=sum(seq[i:i+d])<=k for i in range(len(seq)-d+1))
    print('Certainty and one-pair arithmetic, critical pairs and rank windows verified.')

    # Additional examples in the reading guides.
    M=comb(12,2)
    def coverage(e):
        return F(M-max(0,comb(10,2)-e)-int(e<9),M)
    assert [coverage(e) for e in [0,8,9,45]]==[F(20,66),F(28,66),F(30,66),1]
    assert coverage(9)-coverage(8)==2*(coverage(8)-coverage(7))
    assert F(1,2)*F(2,4)+F(11,100)==F(36,100)>F(35,100)
    assert 8*13**2<37**2
    assert all(4*g*c*d-m*m>=0 for g,c,m,d in [(3,35,-71,24),(8,24,-134,24),(9,35,-61,24),(9,24,-149,35)])
    for eta in [F(0),F(1,3),F(1)]:
        value=(1+eta)/2
        assert value*(1-value)==(1-eta*eta)/4
    print('Two-column coverage, six-coordinate shifts and balanced bipartite roots verified.')
    # The one-pair reference test is squared to avoid a radical.
    weights=[1,1,3]
    eligible=sum(16*a*b<=25 for a,b in combinations(weights,2))
    assert eligible==1 and F(1,3+eligible)==F(1,4)
    # Two lines and a full star on ten unqueried rows.
    def real_loss(s):
        if s<2 or s>10:return F(0)
        return F(comb(12-s,2),66)*(1-F(s,10))*(1-F(1,2**(s-1)))
    score,small=min((1-real_loss(s)-real_loss(12-s),s) for s in range(1,7))
    assert small==3 and round(float(score)*100,6)==70.910866
    m=6
    odds=F((m-5)*(m-1),2*m*(m-4))
    z=odds/(1+odds)
    assert z==F(5,29) and (4-2*(1-z)/m)/(m+1)==F(108,203)
    # First feasible, edge-failure and rank-one failure dimensions.
    ell=4
    assert (ell+1,ell+2,2*ell-1)==(5,6,7)
    print('One-pair risk, real star, complex cycle mixture and nine-vertex dimensions verified.')
    # The dense design and the two-word calibration examples.
    m=100
    e=1900
    a,b=25,74
    r=e-a*(m-a)
    d=b-a-r
    assert a*b+a+r==e and a+r==50
    D=min(r*(m-1-r+2*a),d*(m-1-d))
    p=F(comb(m,2)-e,2*comb(102,2))
    q=F(6*comb(m,3)-3*e*(m-2)+D,8*comb(102,3))
    assert q>p and F(699,1000)<1-q<F(70,100)
    for items,ok in [([1,2,3],True),([1,2,4],False)]:
        assert any(sum(a*b for a,b in zip(items,signs))==0 for signs in product((-1,1),repeat=3))==ok
    print('Dense real coverage and the two-word balance examples verified.')

    # Two lists for a 64-axis bank. These are counts, not CPU times.
    assert comb(64,8)==4426165368 and 2*64*63==8064
    # The cost of distributing a point evenly over its seven rotations.
    q=7
    delta=F(1,49)
    spread=sum(F(min(j,q-j),q*q) for j in range(q))
    assert delta<=F(1,q)
    assert q*delta*spread==F(q*q//4,q)*delta==F(12,343)
    # The four-cycle excess solves 4t^2+4t=1. Bound it rationally.
    def cycle(t):return 4*t*t+4*t
    assert cycle(F(20710,100000))<1<cycle(F(20711,100000))
    # Dense graph at an intermediate budget. Account for both line sizes.
    N,m,e,j=87,85,1385,21
    b=m-1-j
    rem=e-j*(m-j)
    diff=b-j-rem
    assert j*4>=m-1 and rem==41 and j*b+b-diff==e
    assert j*(m-j)<=e<(j+1)*(m-j-1)
    pair=F(comb(m,2)-e,2*comb(N,2))
    def result(D):
        triple=F(6*comb(m,3)-3*e*(m-2)+D,8*comb(N,3))
        return 1-max(pair,triple)
    first=result(rem*(m-1-rem+2*j))
    second=result(diff*(m-1-diff))
    assert first==F(14918,21199)<second==F(300061,423980)
    assert second-first==F(1701,423980)
    def profile(a,p):
        # x+y=1 and xy=p/2 give this rational recurrence for x^s+y^s.
        u,v=F(2),F(1)
        scores={}
        for s in range(2,41):
            u,v=v,v-p*u/2
            scores[s]=a**s*(1-F(1,2**(s-1)))*v
        return [s for s,w in scores.items() if w==max(scores.values())]
    assert profile(F(1),F(1,50))==[7]
    assert profile(F(19,20),F(1,50))==[5]
    assert profile(F(1),F(2,5))==[2,3]
    # Enumerate the rounded words and compare the coefficients by group.
    for keys,expected in [([0,0],2),([0,1],0)]:
        def exact(bits):
            return all(sum(2*b-1 for b,x in zip(bits,keys) if x==k)==0 for k in set(keys))
        assert sum(map(exact,product((0,1),repeat=2)))==expected
    print('List counts, seven-phase distance, cycle interval, finite rounding, split tests and group sums verified.')

    # Cardinal coefficients on the normalized grid. Since all nodes are
    # positive, the absolute sum is the magnitude at -1.
    for nodes in combinations(range(1, 9), 3):
        for j in nodes:
            cost = F(1)
            for i in nodes:
                if i != j:
                    cost *= F(8+i, abs(j-i))
            assert cost <= F((4*8)**2, factorial(2))

    # For original values 3/4, the two private coordinates of a block
    # enforce one binary sign in its first two rows.
    words = {word for word in product((0, 1), repeat=4)
             if sum(word) == 3 and word[2] == word[3]}
    assert words == {(0, 1, 1, 1), (1, 0, 1, 1)}

    # For gamma = 1/7 the linear and constant bounds meet at delta = 1/7.
    K = 7**2 // 4
    assert F(K, 7)*F(1, 7) == F(K, 7**2) == F(12, 49)

    # The weighted maximum for w = (1, 2, 2) is (sqrt(5)-2)/2.
    assert sum(F(1,w) for w in (1,2,2)) == 2
    assert sum(F(1,w) for w in (3,3,3)) == 1
    assert (2+2*F(11803,100000))**2 < 5 < (2+2*F(11804,100000))**2

    # Width of the uniform bracket at the stated threshold.
    ratio = F(16, 2**15)
    assert ratio + ratio**2 == F(2049, 4194304) < F(49, 100000)
    print('Scaled interpolation, private block signs, phase endpoint, weighted cycle and cut bracket verified.')


def orbit_examples():
    # A record skipped by the envelope at 6/37. Compute the raw median
    # deviations of the discrete cumulative heights for the first three.
    a,h=6,37
    records=[]
    minimum=h
    for q in range(1,h):
        r=q*a%h
        if r<minimum:
            minimum=r
            records.append((q,r))
    assert records[:3]==[(1,6),(7,5),(13,4)]
    costs={}
    deficits={}
    for q,r in records[:3]:
        points=[j*a%h for j in range(q)]
        heights=[h*sum(x<i for x in points)-q*i for i in range(h)]
        median=sorted(heights)[h//2]
        costs[q]=F(sum(abs(x-median) for x in heights),q*h*h)
        deficits[q]=F(r,q*h)
    score=lambda y:(y[1]+13*y[13])/14
    assert score(deficits)==deficits[7]
    assert score(costs)-costs[7]==F(9,7*h*h)
    assert costs[7]==F(438,7*h*h) and score(costs)==F(447,7*h*h)
    # At order nine, split 36 rows between the one- and thirteen-point laws.
    masses={1:F(1,42),13:F(13,462)}
    cap=(1-F(a,h)+deficits[7])/36
    assert cap==F(1,42)
    assert 3*masses[1]==F(1,14) and 33*masses[13]==F(13,14)
    assert all(masses[q]*(1-F(a,h)+deficits[q])==cap for q in masses)
    # The exceptional face at 7/15. Sum the reciprocal
    # contact intervals, counting how many of the N rows use an interval.
    gamma=F(7,15)
    c=1-gamma
    factors=[1/(c+F(q*7%15,15*q)) for q in (1,3,5)]
    assert factors==[1,F(3,2),F(5,3)]
    def sums(N):
        return [((N-i)+i*factors[1],(N-i)+i*factors[2]) for i in range(N+1)]
    for N in range(1,26):
        intervals=sums(N)
        gaps=[(right[0]-left[1])/N for left,right in zip(intervals,intervals[1:])
              if right[0]>left[1]]
        assert len(gaps)==min(N,3)
        assert max(gaps)==F(1,2*N)
    assert sums(3)==[(3,3),(F(7,2),F(11,3)),(4,F(13,3)),(F(9,2),5)]
    for deficit,target,expected in [(F(1,10),F(90,19),True),(F(1,7),F(315,71),False)]:
        assert 3/(c+deficit)==target
        assert any(lo<=target<=hi for lo,hi in sums(3))==expected
        assert (target*6).denominator!=1
    hull=lambda d:F(14,225)+F(2,5)*d
    assert hull(F(1,10))==F(23,225)
    assert hull(F(1,7))==F(188,1575)
    # The second finite optimum comes from the orbit paper's separate
    # exhaustive gap program. Here we check the subtraction only.
    assert hull(F(1,7))-F(62,525)==F(2,1575)
    print('Orbit examples verified: skipped length 7 at 6/37, contact intervals at 7/15 and gap arithmetic.')


if __name__=='__main__':
    orbit_examples()


def visibility():
    """Check every four-bit assignment against three mask families."""
    values = (0, 1, 3, 4)  # units of one quarter
    masks = range(1, 16)
    families = ((15,), (1, 3, 7, 15), masks)

    def worst(bits, family):
        def err(mask):
            total = sum(4 * bits[i] - values[i] for i in range(4) if mask >> i & 1)
            return F(abs(total), 4 * mask.bit_count())
        return max(map(err, family))

    targets = (F(0), F(1, 8), F(1, 4))
    for family, target in zip(families, targets):
        assert min(worst(x, family) for x in product((0, 1), repeat=4)) == target
        assert worst((0, 0, 1, 1), family) == target
    print('Four rows, three visibility rules: 0, 1/8, 1/4.')


def pair_example():
    """Count one column and two new entries on five coordinates."""
    edges = set(combinations(range(5), 2))
    plans = []
    for i in range(5):
        col = {e for e in edges if i in e}
        for extra in combinations(sorted(edges - col), 2):
            plans.append(col | set(extra))
    assert len(plans) == 75
    assert all(len(s) == 6 for s in plans)
    assert all(F(sum(e not in s for s in plans), len(plans)) == F(2, 5)
               for e in edges)
    assert F(1, 10) < F(1, 2 * (5 - 1) - 1)
    assert min(b for b in range(11) if F(10 - b, 10) <= F(2, 5)) == 6
    assert F(10 - 5, 10) == F(1, 2)
    print('Five coordinates: 75 plans, six observed pairs, miss probability 2/5.')


if __name__ == '__main__':
    visibility()
    pair_example()
