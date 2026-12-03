# Specs for the remaining problems (read from LeetCode, restated)

PREMIUM (statement not visible): 3717 3916 3929 3949 3967 3973 4047 4060 4069 4110

## 3579 minOperations(word1: string, word2: string) -> number  [TS, Hard]
Equal-length strings. Split word1 into contiguous pieces. Within each piece you may: replace one char (1 op each), swap two chars (1 op each), reverse the whole piece (1 op). Each index takes part in at most one replace, at most one swap, and at most one reverse. Min total ops so word1 becomes word2.
Ex: "abcdf","dacbe"->4; "abceded","baecfef"->4; "abcdef","fedabc"->2.
Constraints: 1<=n<=100, lowercase.
Known approach: dp over pieces; piece cost = min(cost(s,t), 1+cost(rev(s),t)), cost = pair up mismatches (a,b) with (b,a) as swaps, rest replaces: cost = mismatches - swaps where swaps = sum over unordered pairs {a,b} of min(cnt[a,b],cnt[b,a]).

## 3693 climbStairs(n: number, costs: number[]) -> number  [L, Medium]
Steps 0..n, costs is 1-indexed (costs[i-1] is cost of step i). From step i jump to i+1,i+2,i+3; jumping i->j costs costs[j] + (j-i)^2. Start at 0 cost 0; min cost to reach n.
Ex: 4,[1,2,3,4]->13; 4,[5,1,6,2]->11; 3,[9,8,3]->12.
Constraints: 1<=n==len<=1e5, 1<=costs[i]<=1e4.

## 3757 countEffective(nums: number[]) -> number  [BM, Hard]
Strength = OR of all elements. A subsequence (choice of indices, non-empty) is effective if removing it makes the OR of the remaining elements strictly smaller (OR of empty = 0). Count effective subsequences mod 1e9+7.
Ex: [1,2,3]->3; [7,4,6]->4; [8,8]->1; [2,2,1]->5.
Constraints: 1<=n<=1e5, 1<=nums[i]<=1e6.

## 3797 numberOfRoutes(grid: string[], d: number) -> number  [G, Hard]
'.' free, '#' blocked; n rows, m cols. Route starts at any free cell in bottom row (n-1), ends in top row (0). Each move goes between free cells, Euclidean distance <= d, either stays in the same row or goes up exactly one row. Cannot make two consecutive same-row moves. Count routes (sequences of cells) mod 1e9+7. A route may have zero moves if n==1.
Ex: ["..","#."],1->2; ["..","#."],2->4; ["#"],750->0; [".."],1->4.
Constraints: 1<=n,m<=750, 1<=d<=750.

## 3801 minMergeCost(lists: number[][]) -> number  [BM, Hard]
Each list sorted non-decreasing. Repeatedly merge two lists a,b at cost len(a)+len(b)+|median(a)-median(b)| (median = left-middle element of sorted list). Min total cost to end with one list.
Ex: [[1,3,5],[2,4],[6,7,8]]->18; [[1,1,5],[1,4,7,8]]->10; [[1],[3]]->4; [[1],[1]]->2.
Constraints: 2<=len(lists)<=12, 1<=len(lists[i])<=500, -1e9<=v<=1e9, total length <=2000.

## 3830 longestAlternating(nums: number[]) -> number  [K, Hard]
Alternating subarray: adjacent comparisons alternate strictly < and > (either start). Length 1 counts. You may remove at most one element first, then pick an alternating subarray. Max length.
Ex: [2,1,3,2]->4; [3,2,1,2,3,2,1]->4; [100000,100000]->1.
Constraints: 2<=n<=1e5, 1<=nums[i]<=1e5.

## 3836 maxScore(nums1: number[], nums2: number[], k: number) -> number  [TS, Hard]
Choose exactly k pairs (i1,j1)..(ik,jk) with i strictly increasing and j strictly increasing; score = sum nums1[i]*nums2[j]. Max score.
Ex: [1,3,2],[4,5,1],2->22; [-2,0,5],[-3,4,-1,2],2->26; [-3,-2],[1,2],2->-7.
Constraints: 1<=n,m<=100, -1e6<=v<=1e6, 1<=k<=min(n,m).

## 3840 rob(nums: number[], colors: number[]) -> number  [L, Medium]
Rob houses; you may not rob two adjacent houses that have the same color (adjacent with different colors is fine). Max money.
Ex: [1,4,3,5],[1,1,2,2]->9; [3,1,2,4],[2,3,2,2]->8; [10,1,3,9],[1,1,1,2]->22.
Constraints: 1<=n<=1e5, 1<=nums[i],colors[i]<=1e5.

## 3844 almostPalindromic(s: string) -> number  [PAL, Medium]
A substring is almost-palindromic if removing exactly one character from it gives a palindrome. Length of the longest one.
Ex: "abca"->4; "abba"->4; "zzabba"->5.
Constraints: 2<=n<=2500, lowercase. (Any length-2 substring qualifies, so answer>=2.)

## 3850 countSequences(nums: number[], k: number) -> number  [CNT, Hard]
val=1; for each nums[i] choose multiply, divide (exact rational), or leave. Count choice sequences with final val == k exactly. (Count is at most 3^19, no modulo.)
Ex: [2,3,2],6->2; [4,6,3],2->2; [1,5],1->3.
Constraints: 1<=n<=19, 1<=nums[i]<=6, 1<=k<=1e15.

## 3869 countFancy(l: number, r: number) -> number  [DIG, Hard]
Good: digits strictly increasing or strictly decreasing (single digits are good). Fancy: good, or its digit sum is good. Count fancy in [l,r].
Ex: 8,10->3; 12340,12341->1; 123456788,123456788->0.
Constraints: 1<=l<=r<=1e15.

## 3883 countArrays(digitSum: number[]) -> number  [CNT, Hard]
Count arrays arr (length n) with 0<=arr[i]<=5000, non-decreasing, digit sum of arr[i] == digitSum[i]. Mod 1e9+7.
Ex: [25,1]->6; [1]->4; [2,49,23]->0.
Constraints: 1<=n<=1000, 0<=digitSum[i]<=50.

## 3891 minIncrease(nums: number[]) -> number  [L, Medium]
Index i (0<i<n-1) is special if nums[i] > both neighbours. Op: +1 to any element. First maximise the number of special indices, then minimise total ops for that maximum. Return min ops.
Ex: [1,2,2]->1; [2,1,1,3]->2; [5,2,1,4,3]->4.
Constraints: 3<=n<=1e5, 1<=nums[i]<=1e9.

## 3892 minOperations(nums: number[], k: number) -> number  [SM, Hard]
Circular array; i is a peak if strictly greater than both circular neighbours. Op: +1 to any element. Min ops for at least k peaks, or -1 if impossible.
Ex: [2,1,2],1->1; [4,5,3,6],2->0; [3,7,3],2->-1.
Constraints: 2<=n<=5000, -1e5<=nums[i]<=1e5, 0<=k<=n.

## 3906 countGoodIntegers(l: number, r: number, directions: string) -> number  [DIG, Hard]
directions has exactly three 'D' and three 'R'. For x: zero-pad to 16 digits, place row-major in a 4x4 grid, walk from (0,0) following directions (D=row+1, R=col+1), record 7 digits. x is good if the recorded digits are non-decreasing. Count good x in [l,r].
Ex: 8,10,"DDDRRR"->2; 123456789,123456790,"DDRRDR"->1.
Constraints (ours): 1<=l<=r<=1e15.

## 3915 maxAlternatingSum(nums: number[], k: number) -> number  [LIS, Hard]
Pick a subsequence with consecutive chosen indices at least k apart, whose values strictly alternate (< > < ... or > < > ...); length 1 allowed. Score = sum of values. Max score.
Ex: [5,4,2],2->7; [3,5,4,2,4],1->14; [5],1->5.
Constraints: 1<=n<=1e5, 1<=nums[i]<=1e5, 1<=k<=n.

## 3938 maxSharedSum(grid: number[][]) -> number  [G, Medium]
Player 1 walks (0,0)->(m-1,n-1) moving right/down. Player 2 walks (m-1,0)->(0,n-1) moving right/up. Shared cells = cells on both paths. Max possible sum of shared cells.
Ex: [[1,2,0,-3],[1,-2,1,0],[-4,2,-1,3],[3,-3,3,-2],[-1,-5,0,1]]->4; [[4,-2,-3],[-1,-3,-1],[-4,2,-1]]->3.
Constraints: 2<=m,n<=1000, m*n<=5e5, -100<=v<=100.

## 3939 countValidSubsets(parent: number[], nums: number[], k: number) -> number  [TREE, Hard]
Rooted tree (parent[0]=-1, parent[i]<i). Count non-empty node subsets with no node together with its parent, whose value sum is divisible by k. Mod 1e9+7.
Ex: [-1,0,1],[1,2,3],3->1; [-1,0,0,0],[2,1,2,1],3->2.
Constraints: 1<=n<=1000, 1<=nums[i]<=1e9, 1<=k<=100.

## 3946 maxItems(items: number[][], budget: number) -> number  [KS, Medium]
items[i]=[factor,price], unlimited copies. Buy copies with total price <= budget. For each item type i bought at least once, get one free copy of every other item j (j!=i) whose factor is divisible by factor_i (once per bought type, regardless of copies). Max total copies (bought + free).
Ex: [[6,2],[2,6],[3,4]],9->4; [[2,4],[3,2],[4,1],[6,4],[12,4]],8->10.
Constraints: 1<=len<=1000, 1<=factor,price<=1500, 1<=budget<=1500.

## 3952 maxCoveredValue(nums: number[], s: string) -> number  [L, Medium]
s[i]=='1' means a token at i. Each token may be moved at most once, from i to i-1 (i>0). Covered = index holding a token at the end. Max sum of nums over covered indices. (Two tokens on one index cover it once.)
Ex: [9,2,6,1],"0101"->15; [5,1,4],"001"->4; [9,3,5],"011"->14.
Constraints: 1<=n<=1e5, 1<=nums[i]<=1e5.

## 3954 sumOfGoodIntegers(n: number, k: number) -> number  [DIG, Easy]
Sum of positive x with |n-x|<=k and (n & x)==0.
Ex: 2,3->10; 5,1->0.
Constraints: 1<=n,k<=100.

## 3956 maxSum(nums: number[], m: number, l: number, r: number) -> number  [K, Hard]
Select at least 1 and at most m non-overlapping subarrays, each of length in [l,r]. Max total sum.
Ex: [4,1,-5,2],2,1,3->7; [1,0,3,4],2,1,2->8; [-1,7,-4],1,2,3->6; [-3,-4,-1],2,1,2->-1.
Constraints: 1<=n<=1000, -1e9<=v<=1e9, 1<=m<=n, 1<=l<=r<=n.

## 3957 same as 3956 but n<=1e5, -1e5<=v<=1e5 (WQS / Aliens trick). For our judge use n<=2000-ish and say O(n log) intended.

## 3966 goodIntegers(l: number, r: number, k: number) -> number  [DIG, Hard]
Good: every pair of adjacent digits differs by at most k. Count good in [l,r].
Ex: 10,15,1->3; 201,204,2->2.
Constraints: 10<=l<=r<=1e15, 0<=k<=9.

## 3965 finishTime(n: number, edges: number[][], baseTime: number[]) -> number  [SCHED, Medium]
Tree rooted at 0, edges[i]=[parent,child]. Leaf finish = baseTime[i]. Internal node: earliest/latest = min/max finish among children; finish = latest + (latest - earliest) + baseTime[i]. Return finish time of 0.
Ex: 3,[[0,1],[1,2]],[9,5,3]->17; 3,[[0,1],[0,2]],[4,7,6]->12; 4,[[0,1],[0,2],[2,3]],[5,8,2,1]->18.
Constraints: 1<=n<=1e5, 1<=baseTime[i]<=1e9 (ours: tests keep the answer below 2^53).

## 3976 maxSubarraySum(nums: number[], k: number) -> number  [K, Medium]
Choose exactly one (non-empty) subarray and either multiply all its elements by k, or divide all by k truncating toward zero. Then return the max sum of a non-empty subarray of the result (the two subarrays may differ).
Ex: [1,-2,3,4,-5],2->14; [-5,-4,-3],2->-1.
Constraints: 1<=n<=1e5, -1e5<=v<=1e5, 1<=k<=1e5.

## 3977 minTimeMaxPower(n, edges: number[][], power, cost: number[], source, target) -> number[]  [GRAPH, Hard]
Directed edges [u,v,t]. Signal at source, time 0, given power. Leaving node u along any edge needs remaining power >= cost[u] and uses cost[u]. Return [min time to reach target, max remaining power among paths achieving that min time]; [-1,-1] if unreachable. source==target -> [0,power].
Ex: 5,[[0,1,1],[1,4,1],[0,2,1],[2,3,1],[3,4,1]],4,[2,3,1,1,1],0,4->[3,0]; 3,[[0,1,2],[1,2,2],[2,0,2]],3,[1,1,1],1,1->[0,3]; 4,[[0,1,3],[2,3,4]],3,[1,1,1,1],0,3->[-1,-1].
Constraints: 1<=n<=1000, 0<=edges<=1000, 1<=t<=1e5(?), 1<=power<=1000, 1<=cost[i]<=2000.

## 3980 minOperations(s1: string, s2: string) -> number  [STR, Medium]
Ops on s1: turn a '0' into '1'; or turn an adjacent pair "11" into "00". Min ops to make s1==s2, or -1.
Ex: "11","00"->1; "01","10"->3; "1","0"->-1.
Constraints: 1<=n<=1e5.

## 3981 countWays(word1, word2, target) -> number  [TS, Hard]
Form target char by char; each char taken from a matching position of word1 or word2; indices used in word1 strictly increase, same for word2; at least one char from each word. Ways differ if some target position uses a different string or index. Mod 1e9+7.
Ex: "abc","bac","abc"->5; "cd","cd","ccd"->4; "xy","xy","xyxy"->2; "ab","cde","ace"->1.
Constraints: all lengths 1..100.

## 3984 divisibleGame(nums: number[]) -> number  [GAME, Medium]
Alice picks k>1 and a subarray [l,r]. Over the subarray, elements divisible by k add to Alice, others add to Bob. diff = Alice - Bob. Take the max diff; among k achieving it take the smallest k. Return (maxdiff * k) mod 1e9+7 (non-negative residue).
Ex: [1,4,6,8]->36; [2,1,2]->6; [1]->1000000005.
Constraints: 1<=n<=1000, 1<=nums[i]<=1e6.

## 3989 maxColumns(grid: number[][], limit: number) -> number  [G, Hard]
Remove columns (keep >=1, order kept). Consistent: for every row and every pair of adjacent kept columns a<b, |grid[i][b]-grid[i][a]| <= limit. Max kept columns.
Ex: [[-2,0,3]],2->2; [[1,-1,1],[2,2,2]],1->2; [[-5,5]],9->1.
Constraints: 1<=m,n<=250, -1e5<=v<=1e5, 0<=limit<=1e5. (O(m n^2) intended; ours smaller.)

## 3995 minimumCost(source: string, target: string, rules: string[][], costs: number[]) -> number  [GRAPH->really 1D DP, Hard]
rules[i]=[pattern,replacement], same length. Apply rules on disjoint ranges of positions (each position used by at most one application). Applying at l requires each pattern char to equal the current char or be '*'; the range becomes replacement; cost = costs[i] + number of '*' in pattern. Positions never touched must already match. Min total cost or -1.
Ex: "hello","world",[["he","wo"],["llo","rld"]],[3,4]->7; "cat","dog",[["c*t","dog"]],[2]->3; "test","next",[["*e*t","next"]],[4]->6; "ab","bc",[["a*","bd"]],[9]->-1.
Constraints: 1<=n<=5000, 1<=rules<=200, 1<=pattern len<=20, 1<=costs<=1000. lowercase (+'*' in patterns).

## 4009 minMaxWait(demand: number[], fuel: number[]) -> number  [SCHED, Hard]
Two dispensers with fuel[0], fuel[1]. Car 0 allowed at time 0; car i allowed when car i-1 starts refuelling. When car i is allowed, pick a dispenser with remaining fuel >= demand[i] (either, if both qualify, regardless of when free). Car waits until that dispenser is free, then refuels for demand[i] seconds using demand[i] fuel. If neither has enough fuel, process stops. Wait = start - allowed time. Among assignments maximising the number of served cars, minimise the max wait. -1 if no car can be served.
Ex: [6,8,4,6,5],[16,13]->6.
Constraints: 1<=n<=50, 1<=demand[i]<=20, 1<=fuel[i]<=50.

## 4016 largestArea(mat: number[][]) -> number  [G, Medium]
Choose two cell-disjoint k x k squares made only of 1s (same k). Max area k*k, or 0 if impossible.
Ex: [[1,1,1,0],[1,1,1,1],[0,0,1,1]]->4; [[0,1],[1,0]]->1; [[0,0],[0,1]]->0.
Constraints: 1<=m,n<=500.

## 4023 minPenalty(n: number, start: number, requests: number[]) -> number  [SCHED, Hard]
Floors 0..n-1, elevator at start at time 0; distinct requested floors, all made at time 0. Each second the elevator moves one floor up or down. A request is fulfilled when first reached (time 0 if it is start). Penalty = sum of fulfil times. Min penalty.
Ex: 6,4,[1,5]->6; 8,3,[3,7,1]->10; 10,5,[0,2,9]->22.
Constraints: 1<=n<=1e9, 1<=len<=1500, distinct.

## 4027 minTime(n: number, start: number, requests: number[][]) -> number  [BM, Hard]
requests[i]=[arrival,floor]. Elevator at start at time 0; each second move up, down, or stay. Request fulfilled when elevator is on its floor at any time >= arrival. Min time when all are fulfilled.
Ex: 9,0,[[0,8],[6,5]]->9; 8,5,[[1,7],[7,3]]->7; 7,3,[[0,5],[0,1],[6,3]]->8.
Constraints: 1<=n<=1e9, 1<=len<=16, 0<=arrival<=1e9.

## 4040 minOperations(nums: number[], sum: number) -> number  [KS, Medium]
Op: replace an element x by 2x or floor(x/2); per element all doublings come before halvings. Min ops so that some subset of the result sums exactly to sum; -1 if impossible.
Ex: [5,6,10],4->3; [10,2],13->3; [6,3],8->-1.
Constraints: 1<=n<=100, 1<=nums[i]<=500, 1<=sum<=5000.

## 4050 minDays(n: number) -> number  [L, Medium]
Each day earn or skip. A streak earns 1,2,3,... on consecutive earning days; a skip resets it. Min days (skips included) to have score exactly n.
Ex: 2->3; 9->6; 12->7.
Constraints: 1<=n<=1e5.

## 4058 maxPulse(nums: number[]) -> number  [K, Medium]
pulse(arr)=arr[0]-arr[1]+arr[2]-... . At most one op: choose l<r and left-rotate nums[l..r] by one ([a,b,c,d]->[b,c,d,a]). Max pulse.
Ex: [1,5,2]->6; [6,4,3]->7; [9,7]->2.
Constraints: 1<=n<=1e5, -1e9<=v<=1e9.

## 4041 minOperations(nums: number[], sum: number) -> number  [KS, Hard]
Same as 4040, but doublings and halvings on an element may be done in any order.
Ex: [10,2],13->3; [6,3],8->2; [2,2],7->-1.
Constraints: 1<=n<=100, 1<=nums[i]<=500, 1<=sum<=5000.

## 4068 maxEarnings(meetings: number[][]) -> number  [SCHED, Hard]
meetings[i]=[start,end,revenue], half-open [start,end). Choose a non-empty set of pairwise non-overlapping meetings; earn their revenue plus, for each pair of consecutive chosen meetings (by start), the idle gap (next start - previous end). Max total.
Ex: [[2,5,4],[6,8,3]]->8; [[3,5,4],[4,7,8],[8,10,3]]->12; [[1,2,2],[4,5,2],[7,9,3]]->11.
Constraints: 1<=n<=1e5, 0<=start<end<=1e9, 1<=revenue<=1e9.

## 4100 minCost(edges: number[][], values: number[]) -> number  [TREE, Hard]
Tree, edges [u,v,c]. Path between two distinct nodes is balanced if XOR of node values on it (endpoints included) has an even popcount. Cost = sum of edge costs. Min cost of a balanced path, or -1.
Ex: [[0,1,4],[0,2,6],[0,3,3],[3,4,5]],[3,1,7,1,3]->7; [[0,1,5],[1,2,10]],[1,7,3]->5; [[0,1,5],[0,2,7],[0,3,9]],[1,3,5,9]->-1.
Constraints: 2<=n<=1e5, 1<=c<=1e9, 1<=values<=1e9.

## 4108 minCost(n: number, colors: string, edges: number[][]) -> number  [TREE, Medium]
Tree rooted at 0. Flip a node's colour (R<->B) at cost = size of its subtree (only that node flips). Make the red nodes form one connected component (no red nodes is fine). Min total cost.
Ex: 3,"RBR",[[0,1],[1,2]]->1; 3,"RBR",[[0,1],[0,2]]->0; 4,"BRRR",[[0,1],[0,2],[0,3]]->2; 3,"BBB",[[0,1],[1,2]]->0.
Constraints: 1<=n<=1e5.
