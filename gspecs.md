# Specs for the newest graph problems (read from LeetCode, restated)

PREMIUM (statement not visible): 3535, 3656, 3787, 3807, 4004

## 3528 baseUnitConversions(conversions: number[][]) -> number[]  [IMPL, Medium]
n unit types 0..n-1; conversions has n-1 rows [source, target, factor]: one unit of source = factor units of target. Unit 0 reaches every unit by a unique chain of forward conversions (a tree rooted at 0). Return for each i the number of units of type i equal to one unit of type 0, modulo 1e9+7.
Ex: [[0,1,2],[1,2,3]] -> [1,2,6]; [[0,1,2],[0,2,3],[1,3,4],[1,4,5],[2,5,2],[4,6,3],[5,7,4]] -> [1,2,3,8,10,6,30,24].
Constraints: 2<=n<=1e5, 1<=factor<=1e9.

## 3532 pathExistenceQueries(n, nums: number[], maxDiff, queries: number[][]) -> boolean[]  [UF, Medium]
nums sorted non-decreasing; edge i-j iff |nums[i]-nums[j]| <= maxDiff. For each query [u,v], is there a path? (u==v is always true.)
Ex: 2,[1,3],1,[[0,0],[0,1]] -> [true,false]; 4,[2,5,6,8],2,[[0,1],[0,2],[1,3],[2,3]] -> [false,false,true,true].
Constraints: 1<=n<=1e5, 0<=nums[i],maxDiff<=1e5, 1<=queries<=1e5.

## 3547 maxScore(n, edges: number[][]) -> number  [CYC, Hard]
Connected undirected graph, every node has degree <= 2 (so it is a path or a cycle). Assign the values 1..n to the nodes (each once). Edge value = product of its endpoints' values; score = sum over edges. Max score.
Ex: 4,[[0,1],[1,2],[2,3]] -> 23; 6,[[0,3],[4,5],[2,0],[1,3],[2,4],[1,5]] -> 82.
Constraints: 1<=n<=5e4, 1<=m<=n. (Verify with brute force over permutations for small n.)

## 3594 minTime(n, k, m, time: number[], mul: number[]) -> float  [BMS, Hard]  cmp=float
n people at camp, boat carries <= k, m cyclic stages starting at stage 0. A group leaving at stage j takes max(time of group) * mul[j]; then stage += floor(d) % m (mod m). If people remain at camp, one person at the destination rows back: return_time = time[r] * mul[current stage]; stage += floor(return_time) % m. Minimise total time; -1 if impossible (e.g. k=1 and n>1).
Ex: 1,1,2,[5],[1.0,1.3] -> 5.0; 3,2,3,[2,5,8],[1.0,1.5,0.75] -> 14.5; 2,1,2,[10,10],[2.0,2.0] -> -1.0.
Constraints: 1<=n<=12, 1<=k<=5, 1<=m<=5, 1<=time[i]<=100, 0.5<=mul[j]<=2.0. Dijkstra over (mask at camp, stage, boat side).

## 3600 maxStability(n, edges: number[][] [u,v,s,must], k) -> number  [MST, Hard]
Undirected edges; must==1 edges have to be in the spanning tree and cannot be upgraded. Up to k upgrades, each doubles one optional edge's strength (once per edge). Stability = min strength in the tree. Max stability of a spanning tree; -1 if none (graph disconnected or mandatory edges form a cycle).
Ex: 3,[[0,1,2,1],[1,2,3,0]],1 -> 2; 3,[[0,1,4,0],[1,2,3,0],[0,2,1,0]],2 -> 6; 3,[[0,1,1,1],[1,2,1,1],[2,0,1,1]],0 -> -1.
Constraints: 2<=n<=1e5, 1<=edges<=1e5, 1<=s<=1e5, 0<=k<=n, no duplicate edges.

## 3604 minTime(n, edges: number[][] [u,v,start,end]) -> number  [DIJK, Medium]
Directed; edge usable at integer time t with start<=t<=end, takes 1 unit. Start at node 0 at time 0; may wait. Min arrival time at n-1, or -1.
Ex: 3,[[0,1,0,1],[1,2,2,5]] -> 3; 4,[[0,1,0,3],[1,3,7,8],[0,2,1,5],[2,3,4,7]] -> 5; 3,[[1,0,1,3],[1,2,3,5]] -> -1.
Constraints: 1<=n<=1e5, 0<=edges<=1e5, 0<=start<=end<=1e9.

## 3607 processQueries(c, connections: number[][], queries: number[][]) -> number[]  [UF, Medium]
Stations 1..c, undirected cables form grids. All online at start. [1,x]: if x online answer x, else smallest online id in x's grid, or -1 if none. [2,x]: x goes offline (connectivity unchanged). Return answers to type-1 queries.
Ex: 5,[[1,2],[2,3],[3,4],[4,5]],[[1,3],[2,1],[1,1],[2,2],[1,2]] -> [3,2,3]; 3,[],[[1,1],[2,1],[1,1]] -> [1,-1].
Constraints: 1<=c<=1e5, 0<=connections<=min(1e5, c(c-1)/2), 1<=queries<=2e5.

## 3608 minTime(n, edges: number[][] [u,v,time], k) -> number  [UF, Medium]
Undirected; at time t all edges with time<=t are removed. Smallest t>=0 such that the graph then has at least k components.
Ex: 2,[[0,1,3]],2 -> 3; 3,[[0,1,2],[1,2,4]],3 -> 4; 3,[[0,2,5]],2 -> 0.
Constraints: 1<=n<=1e5, 0<=edges<=1e5, 1<=time<=1e9, 1<=k<=n, no duplicate edges.

## 3613 minCost(n, edges: number[][] [u,v,w], k) -> number  [MST, Medium]
Connected undirected graph. Remove any edges so that at most k components remain. Component cost = its max edge weight (0 if no edges). Minimise the maximum component cost.
Ex: 5,[[0,1,4],[1,2,3],[1,3,2],[3,4,6]],2 -> 4; 4,[[0,1,5],[1,2,5],[2,3,5]],1 -> 5.
Constraints: 1<=n<=5e4, 0<=edges<=1e5, 1<=w<=1e6, 1<=k<=n, graph connected.

## 3650 minCost(n, edges: number[][] [u,v,w]) -> number  [DIJK, Medium]
Directed weighted edges. Each node u has a switch usable once: on arriving at u you may reverse one incoming edge v->u into u->v and traverse it immediately at cost 2w. Min cost 0 -> n-1, or -1. (Equivalent: add edge v->u... i.e. for each u->v w also v->u with 2w; Dijkstra.)
Ex: 4,[[0,1,3],[3,1,1],[2,3,4],[0,2,2]] -> 5; 4,[[0,2,1],[2,1,1],[1,3,1],[2,3,3]] -> 3.
Constraints: 2<=n<=5e4, 1<=edges<=1e5, 1<=w<=1000.

## 3710 maxPartitionFactor(points: number[][]) -> number  [BIP, Hard]
Split the points into exactly two non-empty groups. Partition factor = min Manhattan distance over pairs in the same group (singleton groups give no pairs). Maximise it. If no group has a pair (n==2), the factor is 0.
Ex: [[0,0],[0,2],[2,0],[2,2]] -> 4; [[0,0],[0,1],[10,0]] -> 11.
Constraints: 2<=n<=500, -1e8<=x,y<=1e8. (Binary search D: edges for pairs with distance < D must be bipartite.)
Note for n>=3: always some group has >=2 points, so the answer is a real distance.

## 3812 minimumFlips(n, edges: number[][], start: string, target: string) -> number[]  [TREE, Hard]
Tree; one operation on edge i toggles both endpoints' bits. Return edge indices of a minimum-length sequence turning start into target, sorted increasing (it is unique: each edge used 0 or 1 times, determined by parity of subtree mismatches). Impossible -> [-1].
Ex: 3,[[0,1],[1,2]],"010","100" -> [0]; 7,[[0,1],[1,2],[2,3],[3,4],[3,5],[1,6]],"0011000","0010001" -> [1,2,5]; 2,[[0,1]],"00","01" -> [-1].
Constraints: 2<=n<=1e5.

## 3887 numberOfEdgesAdded(n, edges: number[][] [u,v,w]) -> number  [UF, Hard]
Start with no edges. Process edges in order (w is 0 or 1); add an edge only if afterwards every cycle has an even weight sum. Return how many were added. (Parity DSU.)
Ex: 3,[[0,1,1],[1,2,1],[0,2,1]] -> 2; 3,[[0,1,1],[1,2,1],[0,2,0]] -> 3.
Constraints: 3<=n<=5e4, 1<=edges<=5e4, u<v, edges distinct.

## 3898 findDegrees(matrix: number[][]) -> number[]  [DEG, Easy]
Symmetric 0/1 adjacency matrix with zero diagonal; return each vertex's degree.
Ex: [[0,1,1],[1,0,1],[1,1,0]] -> [2,2,2]; [[0,1,0],[1,0,0],[0,0,0]] -> [1,1,0]; [[0]] -> [0].
Constraints: 1<=n<=100.

## 3910 evenSumSubgraphs(nums: number[], edges: number[][]) -> number  [BMS, Hard]
nums[i] in {0,1}. Count non-empty node subsets whose induced subgraph is connected and whose value sum is even.
Ex: [1,0,1],[[0,1],[1,2]] -> 2; [1],[] -> 0.
Constraints: 1<=n<=13, edges distinct, u<v.

## 3924 minimumThreshold(n, edges: number[][] [u,v,w], source, target, k) -> number  [DIJK, Hard]
Undirected. For an integer threshold T, edges with w<=T are light, others heavy. Smallest T>=0 such that some source->target path has at most k heavy edges; -1 if target unreachable. source==target -> 0.
Ex: 6,[[0,1,5],[1,2,3],[3,4,4],[4,5,1],[1,4,2]],0,3,1 -> 4; 6,[[0,1,3],[1,2,4],[3,4,5],[4,5,6]],0,4,1 -> -1; 4,[[0,1,2],[1,2,2],[2,3,2],[3,0,2]],0,0,0 -> 0.
Constraints: 1<=n<=1000, 0<=edges<=1000, 1<=w<=1e9, 0<=k<=edges.length. (Binary search T over weights + 0-1 BFS.)

## 3928 minCost(n, prices: number[], roads: number[][] [u,v,cost,tax]) -> number[]  [DIJK, Hard]
Undirected roads. For each shop i: either buy at i (prices[i]), or travel empty to some shop j (road cost each), buy at prices[j], and come back carrying apples paying cost*tax on each road. Forward and return paths may differ. ans[i] = min total.
Ex: 2,[8,3],[[0,1,1,2]] -> [6,3]; 3,[9,4,6],[[0,1,1,3],[1,2,4,2]] -> [8,4,6]; 3,[10,11,1],[[0,2,1,3],[1,2,3,4],[0,1,5,2]] -> [5,11,1].
Constraints: 1<=n<=1000, 1<=prices<=1e9, 0<=roads<=min(n(n-1)/2,2000), 1<=cost<=1e9, 1<=tax<=100, no repeated roads. (Multi-source Dijkstra with weight cost*(1+tax), start dist prices[j].)

## 3970 shortestPath(n, edges: number[][] [u,v,w], labels: string, k) -> number  [BFS/DIJK, Medium]
Directed weighted. Min total weight of a path 0 -> n-1 whose sequence of node labels has no run of more than k equal consecutive characters. Nodes/edges may repeat. -1 if none. (Dijkstra on (node, run length).) A path of one node (n==1) costs 0.
Ex: 3,[[0,1,1],[1,2,1],[0,2,3]],"aab",1 -> 3; same with k=2 -> 2; 3,[[0,1,1],[1,2,1]],"aaa",2 -> -1.
Constraints: 1<=n<=5e4, 0<=edges<=5e4, 1<=w<=1e4, 1<=k<=50.

## 4003 minCost(m, n, penalty: number[][]) -> number  [DIJK, Hard]
Grid m x n; entering cell (i,j) costs (i+1)*(j+1). Start at (0,0) paying 1. Actions numbered from 1: each action moves to an adjacent cell or waits. Odd actions should move right/down, even actions left/up. A move following the rule pays only the destination's entry cost; a move breaking it pays entry cost + penalty[i][j] of the cell moved FROM; waiting in (i,j) pays penalty[i][j]. Parity flips after every action. Min total cost to reach (m-1,n-1).
Ex: 2,2,[[5,3],[1,4]] -> 8; 2,2,[[0,7],[3,2]] -> 7; 2,3,[[8,0,9],[7,4,1]] -> 12.
Constraints (assumed): 1<=m,n, m*n<=1e5, 0<=penalty<=1e5. (Dijkstra over (cell, parity).)

## 4046 minCost(grid: number[][], k) -> number  [BFS/DIJK, Hard]
Move in 4 directions from (0,0) to (m-1,n-1); cost = sum of visited cell values (start and end included, repeats counted each time). A turn = direction change between consecutive moves. Min cost with at most k turns, -1 if impossible. 1x1 grid -> grid[0][0].
Ex: [[2,7,3],[1,4,5]],1 -> 12; [[4,1,9],[3,2,5],[4,8,6]],2 -> 20; [[1,9],[3,4]],0 -> -1.
Constraints: 1<=m,n<=75, 0<=grid<=1000, 0<=k<min(m,n).
