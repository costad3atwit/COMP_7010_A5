# COMP 7010 Assignment 5: Approximation Algorithms
# AI DISCLAIMER: Claude was used to generate the empty file skeleton (method stubs,
# docstrings and section headers). All implementations are my own.

import itertools
import math
import random
import time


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
        print(f"Approximate Ratio {max(approx_ratios)}")
        print(f"Greedy Ratio {max(greedy_ratios)}")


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
    raise NotImplementedError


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
    """
    raise NotImplementedError


def nearest_neighbor(D):
    """
    Nearest neighbor tour from city 0 (tie: smaller city number).

    Args:
        D: n x n distance matrix
    Returns:
        (tour, length)
    """
    raise NotImplementedError


def tsp_exact(D):
    """
    Best tour by brute force (may reuse Assignment 4 code).

    Args:
        D: n x n distance matrix
    Returns:
        (tour, length)
    """
    raise NotImplementedError


def is_metric(D):
    """
    Check the triangle inequality D[i][j] <= D[i][k] + D[k][j] for every i, j, k.

    Args:
        D: n x n distance matrix
    Returns:
        True if D is metric, False otherwise
    """
    raise NotImplementedError


TEST_D = [[0, 1, 2, 2, 2],
          [1, 0, 1, 1, 2],
          [2, 1, 0, 2, 1],
          [2, 1, 2, 0, 20],
          [2, 2, 1, 20, 0]]


def test_a2():
    """
    Test: TEST_D (non-metric).
    Experiment 1: n = 6..10, 10 city-block instances each; ratio vs tsp_exact.
    Experiment 2: n = 50, 100, 200, 10 instances each; length / tree weight.
    """
    print("\nTest A2: Metric TSP")


# A3. Knapsack FPTAS
def knapsack_fptas(items, W, eps):
    """
    Knapsack approximation scheme using rounded values.

    Args:
        items: list of (weight, value)
        W: capacity
        eps: accuracy parameter, 0 < eps < 1
    Returns:
        (value, take) where take is a 0/1 list in original item order
    """
    raise NotImplementedError


def knapsack_dp(items, W):
    """
    Week 2 O(nW) dynamic program for the exact best value (may reuse Assignment 4 code).

    Args:
        items: list of (weight, value)
        W: capacity
    Returns:
        best value
    """
    raise NotImplementedError


def knapsack_fractional_bound(items, W):
    """
    Week 10 fractional knapsack upper bound.

    Args:
        items: list of (weight, value)
        W: capacity
    Returns:
        fractional bound (never below the best value)
    """
    raise NotImplementedError


TEST_ITEMS = [(4, 40), (7, 42), (5, 25), (3, 12)]
TEST_W = 10


def test_a3():
    """
    Test: class example (TEST_ITEMS, TEST_W) with eps = 0.5.
    Experiment 1: n = 50, 100; 5 instances; eps = 0.5, 0.2, 0.1, 0.05 vs knapsack_dp.
    Experiment 2: huge instance (n = 100, large weights), eps = 0.1 vs fractional bound.
    """
    print("\nTest A3: Knapsack FPTAS")


# ========= PART B - By hand =========

# done by hand, included in pdf writeup
