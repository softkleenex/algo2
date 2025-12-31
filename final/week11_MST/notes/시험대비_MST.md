# Week 11 - MST (Minimum Spanning Tree) 시험 대비

## 목차
1. [MST 기본 개념](#1-mst-기본-개념)
2. [Edge 클래스](#2-edge-클래스)
3. [Weighted Undirected Graph (WUGraph)](#3-weighted-undirected-graph-wugraph)
4. [Union-Find 자료구조](#4-union-find-자료구조)
5. [IndexMinPQ](#5-indexminpq)
6. [Kruskal's Algorithm](#6-kruskals-algorithm)
7. [Prim's Algorithm (Lazy)](#7-prims-algorithm-lazy)
8. [Prim's Algorithm (Eager)](#8-prims-algorithm-eager)
9. [필수 암기 퀴즈 문제](#9-필수-암기-퀴즈-문제)

---

## 1. MST 기본 개념

### 1.1 정의
- **Spanning Tree**: 그래프의 모든 정점을 포함하면서 사이클이 없는 연결된 부분 그래프
- **Minimum Spanning Tree (MST)**: Spanning Tree 중 간선 가중치의 합이 최소인 트리
- V개의 정점을 가진 그래프의 MST는 정확히 **V-1개의 간선**을 가짐

### 1.2 Cut Property
MST를 찾는 알고리즘의 핵심 이론적 기반

**정의**:
- **Cut**: 그래프의 정점 집합을 두 개의 분리된 집합으로 나누는 것
- **Crossing Edge**: Cut을 가로지르는 간선 (한쪽 끝점은 S에, 다른 끝점은 V-S에)

**Cut Property 정리**:
> 어떤 Cut (S, V-S)을 가로지르는 간선들 중 **최소 가중치를 가진 간선**은 반드시 어떤 MST에 포함된다.

**증명 (귀류법)**:
1. e를 Cut의 최소 가중치 crossing edge라 하자
2. e가 MST T에 포함되지 않는다고 가정
3. T에 e를 추가하면 사이클 생성 → 이 사이클은 다른 crossing edge f를 포함
4. T' = T - {f} + {e}는 여전히 spanning tree
5. weight(e) ≤ weight(f)이므로 weight(T') ≤ weight(T)
6. T가 MST인데 더 작은 가중치의 tree 존재 → 모순
7. 따라서 e는 반드시 어떤 MST에 포함됨

**활용**:
- Kruskal과 Prim 알고리즘의 정확성을 보장하는 핵심 원리

---

## 2. Edge 클래스

### 2.1 구현

```python
class Edge:
    def __init__(self, v, w, weight):
        # 작은 정점 번호를 v에 저장 (정렬 편의성)
        if v <= w:
            self.v, self.w = v, w
        else:
            self.v, self.w = w, v
        self.weight = weight

    def __lt__(self, other):  # < 연산자
        return self.weight < other.weight

    def __gt__(self, other):  # > 연산자
        return self.weight > other.weight

    def __eq__(self, other):  # == 연산자
        return (self.v == other.v and
                self.w == other.w and
                self.weight == other.weight)

    def __str__(self):
        # v-w 순서로 출력 (v < w)
        return f"{self.v}-{self.w} ({self.weight})"

    def other(self, v):
        # v가 아닌 다른 정점 반환
        if self.v == v:
            return self.w
        else:
            return self.v
```

### 2.2 주요 특징
- **생성자**: 작은 정점 번호를 항상 v에 저장
- **비교 연산**: 가중치를 기준으로 비교 (PriorityQueue 정렬에 사용)
- **__str__**: v-w 순서로 출력 (v < w 보장)
- **other(v)**: 주어진 정점이 아닌 다른 정점 반환

### 2.3 예시

```python
e1 = Edge(2, 1, 0.5)
print(e1)           # 1-2 (0.5)  ← v에 작은 값 저장됨
print(e1.other(1))  # 2
print(e1.other(2))  # 1

e2 = Edge(1, 2, 0.3)
print(e1 < e2)      # False (0.5 > 0.3)
print(e1 > e2)      # True
```

---

## 3. Weighted Undirected Graph (WUGraph)

### 3.1 구현

```python
class WUGraph:
    def __init__(self, V):
        self.V = V              # 정점의 개수
        self.E = 0              # 간선의 개수
        self.adj = [[] for _ in range(V)]  # 인접 리스트
        self.edges = []         # 모든 간선 리스트

    def addEdge(self, v, w, weight):
        e = Edge(v, w, weight)
        self.adj[v].append(e)   # v의 인접 리스트에 추가
        self.adj[w].append(e)   # w의 인접 리스트에 추가
        self.edges.append(e)    # 전체 간선 리스트에 추가
        self.E += 1
```

### 3.2 주요 특징
- **adj[v]**: 정점 v에 인접한 간선들의 리스트
- **edges**: 그래프의 모든 간선 리스트 (Kruskal에서 사용)
- **중요**: 하나의 Edge 객체를 adj[v], adj[w], edges에 모두 공유

### 3.3 예시

```python
g = WUGraph(4)
g.addEdge(0, 1, 0.5)
g.addEdge(1, 2, 0.3)

# adj[1]에는 정점 1에 인접한 모든 간선이 저장됨
print(g.adj[1])  # [0-1 (0.5), 1-2 (0.3)]
```

---

## 4. Union-Find 자료구조

### 4.1 Weighted Quick Union 구현

```python
class UF:
    def __init__(self, V):
        self.ids = []   # ids[i]: i의 부모
        self.size = []  # size[i]: i를 루트로 하는 트리의 크기
        for idx in range(V):
            self.ids.append(idx)
            self.size.append(1)

    def root(self, i):
        while i != self.ids[i]:
            i = self.ids[i]
        return i

    def connected(self, p, q):
        return self.root(p) == self.root(q)

    def union(self, p, q):
        id1, id2 = self.root(p), self.root(q)
        if id1 == id2: return

        # 작은 트리를 큰 트리 아래에 연결
        if self.size[id1] <= self.size[id2]:
            self.ids[id1] = id2
            self.size[id2] += self.size[id1]
        else:
            self.ids[id2] = id1
            self.size[id1] += self.size[id2]
```

### 4.2 시간 복잡도
- **root()**: O(log N)
- **connected()**: O(log N)
- **union()**: O(log N)

### 4.3 핵심 최적화
- **Weighted Union**: 작은 트리를 큰 트리에 연결하여 트리 높이를 log N으로 제한
- **Path Compression**: root()에서 경로상의 모든 노드를 루트에 직접 연결 (선택적)

---

## 5. IndexMinPQ

### 5.1 개념
- 인덱스 기반 최소 우선순위 큐
- 각 원소에 고유한 인덱스를 부여하고, 키 값을 기준으로 우선순위 관리
- **핵심**: decreaseKey, increaseKey, changeKey 연산 지원

### 5.2 주요 변수

```python
self.maxN = maxN        # 최대 원소 개수
self.n = 0              # 현재 원소 개수
self.keys = [None] * (maxN+1)  # keys[i]: 인덱스 i의 키 값
self.pq = [-1] * (maxN+1)      # pq[i]: 힙 위치 i에 있는 원소의 인덱스
self.qp = [-1] * maxN          # qp[i]: 인덱스 i의 힙 위치 (pq의 역)
```

**관계**:
- `pq[qp[i]] = i` (인덱스 i는 힙 위치 qp[i]에 있음)
- `qp[pq[j]] = j` (힙 위치 j에는 인덱스 pq[j]가 있음)

### 5.3 핵심 연산

#### 5.3.1 insert(i, key)
```python
def insert(self, i, key):
    self.n += 1
    self.qp[i] = self.n
    self.pq[self.n] = i
    self.keys[i] = key
    self.swimUp(self.n)
```
- 시간복잡도: **O(log N)**

#### 5.3.2 delMin()
```python
def delMin(self):
    minIndex = self.pq[1]
    minKey = self.keys[minIndex]
    self.exch(1, self.n)
    self.n -= 1
    self.sink(1)
    self.qp[minIndex] = -1
    self.keys[minIndex] = None
    return minKey, minIndex  # (키, 인덱스) 튜플 반환
```
- 시간복잡도: **O(log N)**

#### 5.3.3 decreaseKey(i, key)
```python
def decreaseKey(self, i, key):
    self.keys[i] = key
    self.swimUp(self.qp[i])  # 위로만 이동
```
- 시간복잡도: **O(log N)**
- 키가 작아졌으므로 swimUp만 수행

#### 5.3.4 increaseKey(i, key)
```python
def increaseKey(self, i, key):
    self.keys[i] = key
    self.sink(self.qp[i])  # 아래로만 이동
```
- 시간복잡도: **O(log N)**
- 키가 커졌으므로 sink만 수행

#### 5.3.5 changeKey(i, key)
```python
def changeKey(self, i, key):
    self.keys[i] = key
    self.swimUp(self.qp[i])  # 위로 이동 시도
    self.sink(self.qp[i])    # 아래로 이동 시도
```
- 시간복잡도: **O(log N)**
- 어느 방향으로 이동할지 모르므로 둘 다 수행

### 5.4 보조 연산

```python
def contains(self, i):
    return self.qp[i] != -1  # O(1)

def keyOf(self, i):
    return self.keys[i]  # O(1)

def swimUp(self, idx):
    while idx > 1 and self.greater(idx//2, idx):
        self.exch(idx, idx//2)
        idx = idx//2

def sink(self, idx):
    while 2*idx <= self.n:
        child = 2*idx
        if child < self.n and self.greater(child, child+1):
            child = child+1
        if not self.greater(idx, child): break
        self.exch(idx, child)
        idx = child

def exch(self, i, j):
    self.pq[i], self.pq[j] = self.pq[j], self.pq[i]
    self.qp[self.pq[i]] = i
    self.qp[self.pq[j]] = j
```

---

## 6. Kruskal's Algorithm

### 6.1 알고리즘 개요
1. 모든 간선을 가중치 오름차순으로 정렬
2. 정렬된 간선을 순서대로 검사
3. 사이클을 만들지 않으면 MST에 추가 (Union-Find로 검사)
4. V-1개의 간선을 선택하면 종료

### 6.2 구현

```python
def mstKruskal(g):
    edgesInMST = []
    weightSum = 0

    # 모든 간선을 Priority Queue에 추가 (자동 정렬)
    pq = PriorityQueue()
    for e in g.edges:
        pq.put(e)

    # Union-Find 초기화
    uf = UF(g.V)

    # 간선을 하나씩 검사
    while not pq.empty() and len(edgesInMST) < g.V-1:
        e = pq.get()

        # 사이클을 만들지 않는 경우에만 추가
        if not uf.connected(e.v, e.w):
            uf.union(e.v, e.w)
            edgesInMST.append(e)
            weightSum += e.weight

    return edgesInMST, weightSum
```

### 6.3 시간 복잡도
- **정렬**: O(E log E)
- **Union-Find**: O(E log V)
- **전체**: **O(E log E)** (정렬이 지배적)

### 6.4 특징
- 간선 중심 알고리즘
- 희소 그래프(E가 작을 때)에 유리
- 구현이 간단함

---

## 7. Prim's Algorithm (Lazy)

### 7.1 알고리즘 개요
1. 임의의 정점에서 시작 (보통 정점 0)
2. MST에 포함된 정점에서 나가는 모든 간선을 우선순위 큐에 추가
3. 우선순위 큐에서 최소 간선 선택
4. 양 끝점이 모두 MST에 포함되어 있으면 무시 (lazy)
5. 아니면 MST에 추가하고 새 정점의 간선들을 큐에 추가
6. V-1개 간선 선택 시 종료

### 7.2 구현

```python
def mstPrimLazy(g):
    def include(v):
        included[v] = True
        for e in g.adj[v]:
            if not included[e.other(v)]:
                pq.put(e)

    edgesInMST = []
    included = [False] * g.V
    weightSum = 0
    pq = PriorityQueue()

    include(0)  # 정점 0에서 시작

    while not pq.empty() and len(edgesInMST) < g.V-1:
        e = pq.get()

        # 양 끝점 모두 포함되어 있으면 무시
        if included[e.v] and included[e.w]:
            continue

        edgesInMST.append(e)
        weightSum += e.weight

        if not included[e.v]: include(e.v)
        if not included[e.w]: include(e.w)

    return edgesInMST, weightSum
```

### 7.3 시간 복잡도
- **전체**: **O(E log E)**
- 우선순위 큐에 최대 E개 간선 저장

### 7.4 특징
- "Lazy"한 이유: 이미 무효화된 간선도 큐에 남아있음
- 정점 중심 알고리즘
- 구현이 비교적 간단

---

## 8. Prim's Algorithm (Eager)

### 8.1 알고리즘 개요
1. 임의의 정점에서 시작
2. MST에 아직 포함되지 않은 각 정점에 대해 MST에서 연결하는 최소 가중치 간선을 IndexMinPQ에 저장
3. 우선순위 큐에서 최소 간선 선택하여 MST에 추가
4. 새로 추가된 정점의 인접 간선들 검사 후 decreaseKey로 업데이트
5. V-1개 간선 선택 시 종료

### 8.2 구현

```python
def mstPrimEager(g):
    def include(i):
        included[i] = True
        for e in g.adj[i]:
            x = e.other(i)
            if not included[x]:
                if not pq.contains(x):
                    pq.insert(x, e)
                elif e < pq.keyOf(x):
                    pq.decreaseKey(x, e)

    edgesInMST = []
    included = [False] * g.V
    weightSum = 0
    pq = IndexMinPQ(g.V)

    include(0)

    while not pq.isEmpty() and len(edgesInMST) < g.V-1:
        e, w = pq.delMin()  # 최소 간선과 연결되는 정점
        edgesInMST.append(e)
        weightSum += e.weight
        include(w)

    return edgesInMST, weightSum
```

### 8.3 시간 복잡도
- **전체**: **O(E log V)**
- 우선순위 큐에 최대 V개 정점 저장
- decreaseKey: 최대 E번 호출, 각 O(log V)

### 8.4 Lazy vs Eager 비교

| 특성 | Lazy | Eager |
|------|------|-------|
| **PQ 저장 대상** | 간선 (Edge) | 정점 (Vertex) |
| **PQ 크기** | 최대 E | 최대 V |
| **무효 간선 처리** | 큐에 남김 | 즉시 업데이트 |
| **시간복잡도** | O(E log E) | O(E log V) |
| **공간복잡도** | O(E) | O(V) |
| **적합한 그래프** | 모든 그래프 | 밀집 그래프 |

### 8.5 세 알고리즘 비교

| 알고리즘 | 시간 복잡도 | 공간 복잡도 | 특징 |
|---------|------------|------------|------|
| Kruskal | O(E log E) | O(E) | 간선 중심, 희소 그래프 유리 |
| Prim Lazy | O(E log E) | O(E) | 정점 중심, 구현 간단 |
| Prim Eager | O(E log V) | O(V) | 정점 중심, 밀집 그래프 유리 |

---

## 9. 필수 암기 퀴즈 문제

### 문제 1: IndexMinPQ 연산 ⭐⭐⭐

다음 코드의 실행 결과는?

```python
minPQ = IndexMinPQ(10)
minPQ.insert(0, 'E')
minPQ.insert(1, 'X')
minPQ.insert(2, 'A')
minPQ.insert(3, 'M')
minPQ.insert(4, 'P')
minPQ.insert(5, 'L')
minPQ.insert(6, 'E')
minPQ.changeKey(2, 'R')
minPQ.decreaseKey(1, 'B')
minPQ.increaseKey(1, 'C')
minPQ.delMin()
```

**정답**: `('C', 1)`

**해설**:
1. 초기 insert 후: A(인덱스 2)가 루트
2. `changeKey(2, 'R')`: 인덱스 2를 'R'로 변경 → E가 새 루트
3. `decreaseKey(1, 'B')`: 인덱스 1을 'B'로 변경 → B가 새 루트
4. `increaseKey(1, 'C')`: 인덱스 1을 'C'로 변경
   - 'C'가 여전히 최소이므로 루트 유지 (E, L, M, P, R보다 작음)
5. `delMin()`: 루트인 'C' (인덱스 1) 반환

**핵심**:
- increaseKey 후에도 여전히 최소값이면 루트에 유지
- delMin()은 (key, index) 튜플 반환

---

### 문제 2: IndexMinPQ 시간 복잡도 ⭐⭐

decreaseKey() 연산의 시간 복잡도는 O(log N)이다.
increaseKey()와 changeKey() 연산의 시간 복잡도는?

**정답**:
- `increaseKey()`: **O(log N)**
- `changeKey()`: **O(log N)**

**해설**:
- `decreaseKey()`: 키가 작아지므로 swimUp만 수행 → O(log N)
- `increaseKey()`: 키가 커지므로 sink만 수행 → O(log N)
- `changeKey()`: swimUp과 sink 모두 수행하지만, 실제로는 둘 중 하나만 실행됨 → O(log N)
- **핵심**: 모든 연산이 힙의 깊이(log N)에 비례

---

### 문제 3: Edge 클래스 ⭐⭐⭐

다음 코드의 출력 결과는?

```python
e1 = Edge(1, 2, 24)
e2 = Edge(4, 3, 10)
print(e2)
print(e2.other(4))
print(e1 < e2)
```

**정답**:
```
3-4 (10)
3
False
```

**해설**:
- `print(e2)`: Edge 생성자에서 작은 값을 v에 저장하므로 → `3-4 (10)`
- `e2.other(4)`: 4가 아닌 다른 정점 반환 → `3`
- `e1 < e2`: 가중치로 비교, 24 > 10이므로 → `False`

**핵심**:
- Edge는 생성 시 작은 정점을 v에 자동 저장
- 간선 비교는 weight으로만 결정
- other(v)는 v가 아닌 다른 끝점 반환

---

### 문제 4: WUGraph adj[] ⭐⭐

다음 코드를 실행했을 때 출력 결과는? (wugraph8a.txt 파일 기준)

```python
g8a = WUGraph.fromFile("wugraph8a.txt")
print(g8a.adj[5])
```

**정답**:
```
[4-5 (0.35), 5-7 (0.28), 1-5 (0.32)]
```

**해설**:
- `g8a.adj[5]`: 정점 5에 인접한 모든 간선의 리스트
- wugraph8a.txt에서 정점 5와 연결된 간선:
  - 4-5 (0.35)
  - 5-7 (0.28)
  - 1-5 (0.32)
- 파일에서 읽은 순서대로 저장됨

**핵심**:
- adj[v]는 정점 v를 포함하는 모든 Edge 객체의 리스트
- 각 간선은 양쪽 정점의 adj에 모두 저장됨

---

## 추가 연습 문제

### 문제 5: MST 간선 개수
정점이 10개인 그래프의 MST는 몇 개의 간선을 가지는가?

**정답**: **9개** (V-1 = 10-1 = 9)

---

### 문제 6: Cut Property
다음 중 Cut Property에 대한 설명으로 올바른 것은?

A. Cut을 가로지르는 간선 중 최대 가중치 간선은 MST에 포함될 수 없다
B. Cut을 가로지르는 간선 중 최소 가중치 간선은 반드시 MST에 포함된다
C. Cut을 가로지르는 모든 간선은 MST에 포함된다
D. Cut Property는 Kruskal 알고리즘에만 적용된다

**정답**: **B**

**해설**: Cut Property는 MST의 핵심 정리로, Kruskal과 Prim 모두의 이론적 기반이다.

---

### 문제 7: Union-Find
Weighted Quick Union에서 union(p, q) 연산 시 어떤 전략을 사용하는가?

**정답**: **크기가 작은 트리를 큰 트리 아래에 연결**

**해설**: 이를 통해 트리의 높이를 log N으로 제한할 수 있다.

---

### 문제 8: 알고리즘 선택
다음 상황에서 가장 적합한 MST 알고리즘은?

**상황**: 정점 100개, 간선 10,000개인 밀집 그래프

A. Kruskal's Algorithm
B. Prim's Lazy
C. Prim's Eager

**정답**: **C (Prim's Eager)**

**해설**:
- Kruskal: O(E log E) = O(10,000 log 10,000) ≈ O(40,000)
- Prim Lazy: O(E log E) = O(10,000 log 10,000) ≈ O(40,000)
- Prim Eager: O(E log V) = O(10,000 log 100) ≈ O(20,000)

밀집 그래프에서는 Prim Eager가 가장 효율적이다.

---

## 핵심 요약

### MST 알고리즘 비교
1. **Kruskal**: 간선 정렬 → Union-Find로 사이클 검사
2. **Prim Lazy**: 방문 정점에서 나가는 모든 간선을 큐에 추가
3. **Prim Eager**: IndexMinPQ로 각 정점까지의 최소 간선만 유지

### 시간 복잡도
- Kruskal: O(E log E)
- Prim Lazy: O(E log E)
- Prim Eager: O(E log V) ← **밀집 그래프에 유리**

### 자료구조
- **Union-Find**: Weighted Union으로 O(log N) 보장
- **IndexMinPQ**: decreaseKey로 효율적 업데이트, 모든 연산 O(log N)

### 주의사항
- Edge 클래스: 생성자에서 작은 정점을 v에 저장
- IndexMinPQ: pq, qp, keys 세 배열의 관계 이해
- Prim Eager: decreaseKey 조건 확인 (더 작은 간선일 때만)

---

**작성일**: 2025-12-14
**참고 코드**: /Volumes/samsd/workspace_v2/algorithm2/final/week11_MST/[MST] [code]/UndirectedWeightedGraph.py
