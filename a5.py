# COMP 7010 Assignment 5: Approximation Algorithms
# AI DISCLAIMER: Claude was used to generate the empty file skeleton (method stubs,
# docstrings and section headers). All implementations are my own.

import itertools
import math
import random
import time
from fractions import Fraction


# ========= PART A - Code and measure =========

# A1. Vertex Cover
def approx_vertex_cover(n, edges):
    """
    2-approximation vertex cover.
    When an edge has neither end in the cover yet, put both ends in the cover.
    Args:
        n: number of vertices (0 .. n-1)
        edges: list of (u, v) edges, processed in the order given
    Returns:
        set of vertices forming a cover
    """
    cover = set()
    for edge in edges:
        # if u and v both aren't in cover, put both in it
        if edge[0] not in cover and edge[1] not in cover:
            cover.add(edge[0])
            cover.add(edge[1])
    return cover


def greedy_degree_cover(n, edges):
    """
    Greedy vertex cover by most uncovered edges (tie: smaller vertex number).

    repeatedly take the vertex that touches the
    most edges not yet covered (on a tie, the smaller vertex number), until every edge is
    covered.

    Args:
        n: number of vertices (0 .. n-1)
        edges: list of (u, v) edges
    Returns:
        set of vertices forming a cover
    """
    #setup adjacency sets
    cover = set()
    adj = [set() for _ in range(n)]
    for edge in edges:
        adj[edge[0]].add(edge[1])
        adj[edge[1]].add(edge[0])

    #while any adjacency set in adj is non-empty:
        #choose v with the largest len(adj[v]) on a tie take the smaller v
        #add v to the cover
        #for each neighbor u in list(adj[v]), remove v from adj[u] then clear adj[v]
    while any(adj):
        v = max(range(n), key=lambda i: len(adj[i]))
        cover.add(v)
        for u in list(adj[v]):
            adj[u].remove(v)
        adj[v].clear()
    return cover

def exact_vertex_cover(n, edges):
    """
    Smallest vertex cover by brute force over subset sizes 0, 1, 2, ...
    the smallest cover by brute force: try all sets of
    size 0, then 1, then 2, and so on, and return the first set that covers every edge.
    Args:
        n: number of vertices (0 .. n-1)
        edges: list of (u, v) edges
    Returns:
        set of vertices forming a minimum cover
    """
    for size in range(n+1):
        #try all sets of size = size
        covers_sizeN = itertools.combinations(range(n), size)
        for test_cover in covers_sizeN:
            #check if it's a cover
            cover = set(test_cover)
            if all((u in cover or v in cover) for (u,v) in edges):
                return cover
            



def test_a1():
    """
    Tests: star and square graphs.
    Experiment: n = 8, 10, 12, 14, 16; 20 random graphs each (p = 0.3, shuffled edges).
    Prints average and worst ratio of approx_vertex_cover and greedy_degree_cover.
    """
    rng = random.Random(1234)
    print("\nTest A1: Vertex Cover")
    star_n = 6
    star_edges = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]
    assert approx_vertex_cover(star_n,star_edges) == set([0,1])
    assert greedy_degree_cover(star_n,star_edges) == set([0])
    assert exact_vertex_cover(star_n,star_edges) == set([0])

    square_n = 4
    square_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    assert approx_vertex_cover(square_n,square_edges) == set([0,1,2,3])
    assert greedy_degree_cover(square_n,square_edges) == set([0,2])
    assert len(exact_vertex_cover(square_n,square_edges)) == 2

    def is_cover(edges,cover):
        return all((u in cover or v in cover) for (u,v) in edges)

    def random_graph(n, p, rng):
        edges = [(u, v) for u, v in itertools.combinations(range(n), 2)
                if rng.random() < p]
        rng.shuffle(edges)
        return edges

    #
    for n in [8,10,12,14,16]:
        #create 20 graphs for each N
        graphs = []
        approx_ratios = []
        greedy_ratios = []
        while len(graphs)<20:
            graph = []
            while(len(graph)==0): #make sure graphs aren't empty
                graph = random_graph(n,0.3,rng)
            graphs.append(graph)
        for graph in graphs:
            best = exact_vertex_cover(n, graph)
            approx = approx_vertex_cover(n,graph)
            greedy = greedy_degree_cover(n,graph)

            assert is_cover(graph,best)
            assert is_cover(graph,approx)
            assert is_cover(graph,greedy)

            best_len = len(best)
            approx_len = len(approx)
            greedy_len = len(greedy)

            approx_ratios.append(approx_len/best_len)
            greedy_ratios.append(greedy_len/best_len)


        print(f"\nn = {n}")
        print(f"Worst Approximate Ratio {max(approx_ratios)}")
        print(f"Average Approximate Ratio {sum(approx_ratios)/len(approx_ratios)}")
        print(f"Worst Greedy Ratio {max(greedy_ratios)}")
        print(f"Average Greedy Ratio {sum(greedy_ratios)/len(greedy_ratios)}")


# A2. Metric TSP: twice around the tree
def prim_mst(D):
    """
    Minimum spanning tree by Prim's algorithm starting from city 0
    (tie: smaller new city number).

    Args:
        D: n x n distance matrix
    Returns:
        the minimum spanning tree as a list of (parent,child) edges
    """
    n = len(D)
    if n == 0:
        return []

    in_tree = [False] * n
    key = [math.inf] * n    # cheapest known edge weight connecting v to the tree
    parent = [None] * n     # tree endpoint of that cheapest edge
    key[0] = 0

    mst = []
    for _ in range(n):
        # pick the non-tree city with the smallest key (tie: smaller city number)
        v = min((i for i in range(n) if not in_tree[i]), key=lambda i: (key[i], i))
        in_tree[v] = True
        if parent[v] is not None:
            mst.append((parent[v], v))

        # update keys of the remaining cities using edges out of v
        for u in range(n):
            if not in_tree[u] and D[v][u] < key[u]:
                key[u] = D[v][u]
                parent[u] = v
    return mst


def twice_around_tree(D):
    """
    Twice-around-the-tree tour from city 0 (children visited in increasing order).
    build the tree; walk around it starting at city 0, going to the
    children of each city in increasing order; write down each city the first time you reach it
    (skip cities already seen); return to 0. Return (tour, length, mst_weight).
    Args:
        D: n x n distance matrix
    Returns:
        (tour, length, mst_weight)
        tour starts and ends at city 0, e.g. [0, 1, 2, 4, 3, 0]
    """
    n = len(D)
    if n == 0:
        return [], 0, 0

    mst = prim_mst(D)
    mst_weight = sum(D[p][c] for p, c in mst)

    # children lists, sorted so each city's children are visited in increasing order
    children = [[] for _ in range(n)]
    for p, c in mst:
        children[p].append(c)
    for kids in children:
        kids.sort()

    # walking around the tree and skipping repeats = preorder DFS from city 0
    tour = []
    seen = [False] * n
    stack = [0]
    while stack:
        v = stack.pop()
        if seen[v]:
            continue
        seen[v] = True
        tour.append(v)
        # push in reverse so the smallest child is popped first
        stack.extend(reversed(children[v]))
    tour.append(0)  # return to the start

    length = sum(D[tour[i]][tour[i + 1]] for i in range(len(tour) - 1))
    return tour, length, mst_weight


def nearest_neighbor(D):
    """
    Nearest neighbor tour from city 0 (tie: smaller city number).

    Args:
        D: n x n distance matrix
    Returns:
        (tour, length)
        tour starts and ends at city 0, matching twice_around_tree
    """
    n = len(D)
    if n == 0:
        return [], 0

    tour = [0]
    visited = [False] * n
    visited[0] = True
    for _ in range(n - 1):
        cur = tour[-1]
        # closest unvisited city (tie: smaller city number)
        nxt = min((j for j in range(n) if not visited[j]), key=lambda j: (D[cur][j], j))
        visited[nxt] = True
        tour.append(nxt)
    tour.append(0)  # return to the start

    length = sum(D[tour[i]][tour[i + 1]] for i in range(len(tour) - 1))
    return tour, length


def tsp_brute(D):
    """
    Try every tour that starts and ends at city 0, keeping only those where city 1 comes
    before city 2 (the reverse of each tour is the same tour), so (n-1)!/2 tours are checked.
    Returns (length, tour, tours_checked)
    """
    city_count = len(D)
    if city_count <= 2:
        tour = list(range(city_count)) + [0]
        return (sum(D[tour[step]][tour[step + 1]] for step in range(len(tour) - 1)), tour, 1)
    best_length, best_tour = math.inf, None
    tours_checked = 0
    for order in itertools.permutations(range(1, city_count)):
        if order.index(1) > order.index(2):
            continue  # reverse of a tour already checked
        tours_checked += 1
        tour = [0, *order, 0]
        length = sum(D[tour[step]][tour[step + 1]] for step in range(len(tour) - 1))
        if length < best_length:
            best_length, best_tour = length, tour
    return (best_length, best_tour, tours_checked)


def tsp_exact(D):
    """
    Best tour by brute force reusing last weeks assignment

    Args:
        D: n x n distance matrix
    Returns:
        (tour, length)
    """
    length, tour, _ = tsp_brute(D)
    return tour, length


def is_metric(D):
    """
    Check the triangle inequality D[i][j] <= D[i][k] + D[k][j] for every i, j, k.

    Args:
        D: n x n distance matrix
    Returns:
        True if D is metric, False otherwise
    """
    n = len(D)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if D[i][j] > D[i][k] + D[k][j]:
                    return False
    return True

def test_a2():
    """
    Test: TEST_D (non-metric).
    Experiment 1: n = 6..10, 10 city-block instances each; ratio vs tsp_exact.
    Experiment 2: n = 50, 100, 200, 10 instances each; length / tree weight.
    """
    print("\nTest A2: Metric TSP")
    rng = random.Random(1234)
    TEST_D = [[0, 1, 2, 2, 2],
          [1, 0, 1, 1, 2],
          [2, 1, 0, 2, 1],
          [2, 1, 2, 0, 20],
          [2, 2, 1, 20, 0]]
    assert not is_metric(TEST_D)
    tat = twice_around_tree(TEST_D)
    nearest = nearest_neighbor(TEST_D)
    exact = tsp_exact(TEST_D)
    print(f"\nTwice Around the Tree:\nTour: {tat[0]}\nLength: {tat[1]}\nWeight:{tat[2]}")
    print(f"\nNearest Neighbor:\nTour: {nearest[0]}\nLength: {nearest[1]}")
    print(f"\nBest Tour Length: {exact[1]}")
    assert tat == ([0, 1, 2, 4, 3, 0], 25, 4)
    assert nearest == ([0, 1, 2, 4, 3, 0], 25)
    assert exact[1] == 7

    def make_instance(n, rng):
        points = [(rng.randint(0, 100), rng.randint(0, 100)) for _ in range(n)]
        D = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                D[i][j] = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
        assert is_metric(D)
        return D
    
    for n in range(6,11):
        tat_ratios = []
        nn_ratios = []
        for _ in range(10):
            D = make_instance(n,rng)
            best_len = tsp_exact(D)[1]
            tat_len = twice_around_tree(D)[1]
            nn_len = nearest_neighbor(D)[1]
            tat_ratios.append(tat_len/best_len)
            nn_ratios.append(nn_len/best_len)
        print(f"\nn: {n}")
        print(f"Twice Around Tree Ratios:\nAverage:{sum(tat_ratios)/len(tat_ratios)}\nWorst:{max(tat_ratios)}\n")
        print(f"Nearest Neighbor Ratios:\nAverage:{sum(nn_ratios)/len(nn_ratios)}\nWorst:{max(nn_ratios)}\n")

    for n in [50,100,200]:
        tat_ratios = []
        nn_ratios = []
        for _ in range(10):
            D = make_instance(n,rng)
            tat = twice_around_tree(D)
            tat_len = tat[1]
            tat_weight = tat[2]
            nn = nearest_neighbor(D)
            nn_len = nn[1]
            tat_ratios.append(tat_len/tat_weight)
            nn_ratios.append(nn_len/tat_weight)
        print(f"\nn: {n}")
        print(f"Twice Around Tree Ratios:\nAverage:{sum(tat_ratios)/len(tat_ratios)}\nWorst:{max(tat_ratios)}\n")
        print(f"Nearest Neighbor Ratios:\nAverage:{sum(nn_ratios)/len(nn_ratios)}\nWorst:{max(nn_ratios)}\n")



# A3. Knapsack FPTAS
def knapsack_fptas(items, W, eps):
    """
    Knapsack approximation scheme using rounded values.

    Following explanation/steps from: https://www.geeksforgeeks.org/dsa/polynomial-time-approximation-scheme/

    Args:
        items: list of (weight, value)
        W: capacity
        eps: accuracy parameter, 0 < eps < 1
    Returns:
        (value, take) where take is a 0/1 list in original item order
    """
    n = len(items)
    if n == 0:
        return 0, []

    # 1. maxVal = largest value among items that fit on their own (weight <= W)
    fitting = [v for w, v in items if w <= W]
    if not fitting:
        return 0, [0] * n
    max_val = max(fitting)

    # 2. adjustment factor k = (maxVal * eps) / n  (no rounding needed if k < 1)
    k = (max_val * eps) / n
    if k < 1:
        k = 1

    # 3. val'[i] = floor(val[i] / k)
    rounded_items = [(w, math.floor(v / k)) for w, v in items]

    # 4. DP over rounded value: minw[i][p] = min weight using the first i items
    #    to reach rounded value exactly p. Table size is n * P, independent of W.
    P = sum(v for _, v in rounded_items)
    INF = float("inf")
    minw = [[INF] * (P + 1) for _ in range(n + 1)]
    minw[0][0] = 0
    for i in range(1, n + 1):
        w_i, v_i = rounded_items[i - 1]
        prev, cur = minw[i - 1], minw[i]
        for p in range(P + 1):
            cur[p] = prev[p]  # skip item i
            if p >= v_i and prev[p - v_i] + w_i < cur[p]:
                cur[p] = prev[p - v_i] + w_i  # take item i

    # largest rounded value reachable within capacity
    best_p = max(p for p in range(P + 1) if minw[n][p] <= W)

    # trace back: item i was taken iff the entry differs from the row above
    take = [0] * n
    p = best_p
    for i in range(n, 0, -1):
        if minw[i][p] != minw[i - 1][p]:
            take[i - 1] = 1
            p -= rounded_items[i - 1][1]

    # 5. report the true (unrounded) value of the chosen items
    value = sum(v for (_, v), t in zip(items, take) if t)
    return value, take


def knapsack_dp(items, W):
    """
    Copied from a1 with minor tweaks to fit this assignment
    """
    weights = [weight for weight, _ in items]
    profits = [value for _, value in items]
    if len(items) == 0:
        return 0, []
    tab = {}
    for i in range(len(weights)): #iterate over items
        for w in range(W+1): #iterate over bag weights
            if (i == 0 and weights[i] > w) or w == 0:
                #base case
                tab[(i,w)] = 0
            elif i == 0 and weights[i] <= w: #first row when the item can actually fit
                tab[(i,w)] = profits[i]
            elif weights[i] > w:
                #doesn't fit in bag
                tab[(i,w)] = tab[(i-1,w)]
            else:
                tab[(i,w)] = max(tab[(i-1,w)], profits[i] + tab[(i-1,w-weights[i])])
    take = [0] * len(weights)
    i, w = len(weights)-1, W
    while i >= 0:
        #if tab[(i,w)]==tab[(i-1,w)] this item wasn't included, move up
        #else this was included, mark it and move back by item weight
        if i == 0:
            if tab[(i,w)] != 0:
                take[i] = 1
        elif tab[(i,w)] != tab[(i-1,w)]:
            take[i] = 1
            w = w-weights[i]
        i = i-1
    return tab[(len(weights)-1,W)], take



def knapsack_fractional_bound(items, W):
    """
    Week 10 fractional knapsack upper bound.

    Args:
        items: list of (weight, value)
        W: capacity
    Returns:
        fractional bound (never below the best value)
    """
    # From Week 10 knapsack_bb upper_bound
    order = sorted(range(len(items)), key=lambda i: (-Fraction(items[i][1], items[i][0]), i))

    # whole items while they fit, then a fraction of the first that doesn't
    free_space = W
    ub = Fraction(0)
    for i in order:
        weight, value = items[i]
        if weight <= free_space:
            free_space -= weight
            ub += value
        else:
            ub += Fraction(free_space * value, weight)
            break
    return float(ub)


def test_a3():
    """
    Test: class example (TEST_ITEMS, TEST_W) with eps = 0.5.
    Experiment 1: n = 50, 100; 5 instances; eps = 0.5, 0.2, 0.1, 0.05 vs knapsack_dp.
    Experiment 2: huge instance (n = 100, large weights), eps = 0.1 vs fractional bound.
    """
    rng = random.Random(1234)
    print("\nTest A3: Knapsack FPTAS")
    W = 10
    items = [(4,40),(7, 42), (5, 25), (3, 12)]
    eps = 0.5
    K = 5.25
    res = knapsack_fptas(items,W,eps)
    assert res[0] == 65
    assert res[1] == [1,0,1,0]


    def make_instance(n, weight_range, val_range, rng):
        items = [(rng.randint(weight_range[0], weight_range[1]), rng.randint(val_range[0], val_range[1])) for _ in range(n)]
        W = sum(w for w, _ in items) // 2
        return items, W

    epsilons = [0.5, 0.2, 0.1, 0.05]
    for n in [50, 100]:
        instances = []
        for _ in range(5):
            items, W = make_instance(n,weight_range = (1, 100), val_range = (1,1000000), rng = rng)
            best = knapsack_dp(items, W)[0]
            instances.append((items, W, best))

        for eps in epsilons:
            ratios, times = [], []
            exact_count = 0
            for items, W, best in instances:
                start = time.perf_counter()
                value, take = knapsack_fptas(items, W, eps)
                times.append(time.perf_counter() - start)

                assert sum(w for (w, _), t in zip(items, take) if t) <= W
                assert value >= (1 - eps) * best

                ratios.append(value / best)
                if value == best:
                    exact_count += 1
            print(f"\nn: {n}  |  epsilon: {eps}")
            print(f"Worst Ratio: {min(ratios)}\nExactly Best: {exact_count} of 5\nAverage Time: {sum(times) / len(times)}\n")

    
    #huge instance
    items, W = make_instance(100,weight_range = (100000000, 1000000000), val_range = (1,1000), rng = rng)
    eps = 0.1
    start = time.perf_counter()
    value, take = knapsack_fptas(items, W, eps)
    huge_time = time.perf_counter() - start
    frac_bound = knapsack_fractional_bound(items, W)

    print(f"Huge Instance:\nValue: {value}\nTime: {huge_time}\nValue/Fractional Bound: {value/frac_bound}")
            

# ========= PART B - By hand =========

# done by hand, included in pdf writeup
