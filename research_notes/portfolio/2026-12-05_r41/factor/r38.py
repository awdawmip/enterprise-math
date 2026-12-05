"""R38 reference kernels with common R39 public-input validation. See README."""
import csv
import io

M = 225
INPUTS = (77, 91, 119, 217)
B = 9
BLOCKS = (2, 4, 8, 16)
REGISTER_BITS = 24 * B


class Meter:
    def __init__(self):
        self.total = 0

    def charge(self, cost):
        self.total += cost

    def branch(self, test, width=B):
        self.charge(width + 1)
        return test

    def add(self, x, y, width=B):
        self.charge(width)
        return x + y

    def sub(self, x, y):
        self.charge(B)
        return x - y

    def access(self, slots, width):
        self.charge((slots - 1).bit_length() + width)

    def bitlength(self, v):
        self.charge(2 * (B - v.bit_length() + 1) if v else 2*B)
        return v.bit_length()


def advance(x, delta, meter):
    v = meter.add(x, delta)
    if meter.branch(v >= M):
        v = meter.sub(v, M)
    return v


def wheel(supplied_m):
    meter = Meter()
    meter.charge(8)
    if not meter.branch(supplied_m == M,8):
        raise ValueError("wrong public modulus")
    qr = [False] * M
    for x in range(M):
        meter.access(M, 1)
    v, delta = 0, 1
    for x in range(M):
        meter.access(M, 1)
        qr[v] = True
        if x + 1 < M:
            v = advance(v, delta, meter)
            delta = advance(delta, 2, meter)
    return qr, meter.total


def period(n, meter, supplied_t):
    meter.charge(2 * 3 * B**2)   # two unsigned divmod operations
    a, b = n % 3, n % 5
    meter.charge(3*B + 1 + 2*B + 2*B**2)  # equality, OR, two muxes, multiply
    t = (9 if a == 1 else 3) * (25 if b in (1, 4) else 5)
    # Same validation in re-executed R38 indexes and occurrence lists.
    # Reuse both remainders already computed by the original period derivation.
    meter.charge(8)
    if not (meter.branch(n >= 1) and meter.branch(n < M)
            and meter.branch(bool(n & 1),1) and meter.branch(a != 0,2)
            and meter.branch(b != 0,3) and meter.branch(t == supplied_t,8)):
        raise ValueError("invalid public N or period")
    return t


def workload():
    s,d,v = 7,62,11
    meter = Meter()
    pairs = []
    for j in range(257):
        pairs.append((s,meter.add(v,1)))
        if j != 256:
            s = advance(s,d,meter)
            d = advance(d,86,meter)
            v = advance(v,71,meter)
    assert pairs == [((43*j*j+19*j+7)%M,1+(71*j+11)%M) for j in range(257)]
    assert len(set(pairs))==225 and pairs[225:] == pairs[:32]
    return pairs,meter.total


def oracle(n,s,l,shift):
    # Enumerate y residues, then visit every integer in the actual window.
    return sum(any((y*y-(x*x-n))%M==0 for y in range(M))
               for x in range(s+shift,s+l+shift))


def serial(rows):
    out = io.StringIO()
    csv.writer(out,lineterminator='\n').writerows(rows)
    return out.getvalue()



def square_start(n, meter):
    """Return ceil sqrt(n), its square and the next odd difference."""
    c, square, diff = 0, 0, 1
    while meter.branch(square < n):
        square = meter.add(square, diff)
        diff = meter.add(diff, 2)
        c = meter.add(c, 1)
    return c, square, diff


def tree_cost(block):
    """Ripple-adder cell stages in a balanced population-count tree."""
    return sum((block >> k) * k for k in range(1, block.bit_length()))


def short_tree_cost(length):
    """Compile a balanced popcount with permanently absent high lanes removed."""
    weights = [1]*length
    cost = 0
    while len(weights) > 1:
        merged = []
        for i in range(0,len(weights)-1,2):
            a,b = weights[i:i+2]
            cost += max(a,b).bit_length()
            merged.append(a+b)
        if len(weights)%2:
            merged.append(weights[-1])
        weights = merged
    return cost


class Index:
    def __init__(self, n, qr, folded, block, supplied_t):
        self.folded = folded
        self.block = block  # zero selects the explicit prefix table
        meter = Meter()
        meter.charge(8)
        self.t = period(n, meter, supplied_t)
        self.c, square, diff = square_start(n, meter)
        self.common_input = meter.total

        self.h = self.t // 2
        self.m = self.h - 1 if folded else self.t - 1
        self.block_count = (self.m + block - 1) // block if block else 0
        self.directory_count = self.m // block if block else 0
        self.header = 28 if folded else 24
        # A fixed, unrolled schedule taps the last retained prefix and the
        # last directory boundary while the packed row is being produced.
        retained = []
        running = 0
        max_sample = 0
        final = self.h if folded else self.t - 1
        v = meter.sub(M, n) if folded else meter.sub(square, n)
        if folded:
            diff = 1
        for i in range(final + 1):
            meter.access(M, 1)
            flag = int(qr[v])
            if folded and i == 0:
                center = flag
            else:
                if i < final:
                    meter.access(self.m, 1)
                    retained.append(flag)
                running = meter.add(running, flag)
                if block and len(retained) == block * self.directory_count and i < final:
                    max_sample = running
                if i == final - 1:
                    max_prefix = running
            if i < final:
                v = advance(v, diff, meter)
                diff = advance(diff, 2, meter)
        # K = 2*running + center for the half row, so its low bit carries center.
        self.k = meter.add(running << 1, center) if folded else running
        self.wk = meter.bitlength(self.k)
        self.marks_setup = meter.total - self.common_input
        assert len(retained) == self.m

        if block and not self.directory_count:
            self.width = 0  # this public layout contains no directory
        else:
            self.width = meter.bitlength(max_sample if block else max_prefix)
        self.fields = []
        self.row = retained if block else None
        acc = 0
        if block:
            for q in range(self.directory_count):
                meter.access(self.block_count, block)
                meter.charge(tree_cost(block))
                count = sum(retained[q*block:(q+1)*block])
                acc = meter.add(acc,count,self.wk)
                if self.width:
                    meter.access(self.directory_count,self.width)
                self.fields.append(acc)
            self.payload = self.m + self.directory_count*self.width
        else:
            for bit in retained:
                meter.access(self.m,1)
                acc = meter.add(acc,bit,self.wk)
                if self.width:
                    meter.access(self.m,self.width)
                self.fields.append(acc)
            self.payload = self.m*self.width

        assert max((v.bit_length() for v in self.fields),default=0) == self.width
        meter.charge(self.header)
        self.stored = self.payload + self.header
        self.setup = meter.total
        self.index_setup = self.setup - self.common_input - self.marks_setup
        # Prescribed implementation reserves its result arena and a 24-word
        # register bank. The block index builds the row directly in its arena.
        self.scratch = REGISTER_BITS + (0 if block else self.m)
        self.peak = M + self.stored + self.scratch

    def rank(self, a, meter):
        """Prefix of the retained packed row; 0 <= a <= m."""
        if meter.branch(a == 0):
            return 0
        if not self.block:
            if self.width:
                meter.access(self.m, self.width)
            return self.fields[a-1]
        b = self.block
        if self.m < b:
            # One statically short block: q=0, 0<a<=m and the sample is zero.
            meter.access(1,self.m)
            meter.charge(self.m*(self.m.bit_length()+1)+short_tree_cost(self.m))
            return sum(self.row[:a])
        q, u = divmod(a,b)  # fixed wiring for a power-of-two block
        val = 0
        if self.directory_count and self.width:
            if meter.branch(q != 0,self.directory_count.bit_length()):
                meter.access(self.directory_count,self.width)
                val = self.fields[q-1]
        if meter.branch(u != 0,b.bit_length()-1):
            chunk = self.row[b*q:b*(q+1)]
            meter.access(self.block_count,len(chunk))
            meter.charge(b*b.bit_length() + tree_cost(b))
            val = meter.add(val,sum(chunk[:u]),self.wk)
        return val

    def remainder(self, r, meter):
        if not self.folded:
            return self.rank(r,meter)
        if meter.branch(r == 0):
            return 0
        if meter.branch(r <= self.h):
            a = meter.sub(r,1)
            return meter.add(self.k & 1,self.rank(a,meter),self.wk)
        if meter.branch(r == self.h+1):
            # ceil(K/2). Half and low bit are wires.
            return meter.add(self.k >> 1,self.k & 1,self.wk)
        a = meter.sub(self.t,r)
        meter.charge(self.wk)
        return self.k - self.rank(a,meter)

    def whole(self, y, upper, meter):
        count = 0
        for j in reversed(range((upper//self.t).bit_length())):
            threshold = self.t << j
            if meter.branch(y >= threshold):
                y = meter.sub(y,threshold)
                count = meter.add(count,self.k << j)
        return meter.add(count,self.remainder(y,meter))

    def query(self, start, length, meter):
        # All four public values obey c<=15. An unfolded row incorporates c.
        bound = 15 if self.folded else 0
        if self.folded:
            start = meter.add(start,self.c)
        end = meter.add(start,length)
        top = self.whole(end,2*M-1+bound,meter)
        bottom = self.whole(start,M-1+bound,meter)
        return meter.sub(top,bottom)


def frontier(rows):
    axes = ('stored_bits','setup_cached','query_stream')
    return [x for x in rows if not any(
        all(y[k] <= x[k] for k in axes) and any(y[k] < x[k] for k in axes)
        for y in rows)]
