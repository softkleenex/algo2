# Week 11: MST (Minimum Spanning Tree)

> Kruskal, Prim (Lazy/Eager), Cut Property, Union-Find, IndexMinPQ

---

## 📚 목차
1. [핵심 개념](#핵심-개념)
2. [알고리즘 비교](#알고리즘-비교)
3. [코드 구현](#코드-구현)
4. [퀴즈 문제](#퀴즈-문제)

---


## 핵심 개념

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


---

## 📝 퀴즈 문제

# Week 11 - MST (Minimum Spanning Tree) 퀴즈

## Part 1: MST 기초 개념 (pp.1-30)

### Q1. Spanning Tree 식별
**다음 중 그래프 G의 spanning tree인 것을 모두 고르시오.**

<details>
<summary>정답</summary>
Spanning Tree 조건:
1. G의 subgraph이며
2. Tree (connected & acyclic)
3. 모든 정점 포함

따라서 모든 정점을 포함하고, 연결되어 있으며, cycle이 없는 subgraph가 정답
</details>

---

### Q2. 연결 그래프 조건
**MST의 입력 그래프 G는 왜 '연결'된 그래프여야 하나?**

<details>
<summary>정답</summary>
연결되지 않은 그래프에서는 모든 정점을 포함하는 Tree를 만들 수 없기 때문. Spanning Tree는 모든 정점을 연결해야 하므로 입력 그래프가 반드시 연결되어 있어야 함.
</details>

---

### Q3. 서로 다른 MST 찾기
**각 그래프에서 서로 다른 MST를 다 찾아 보시오.**

<details>
<summary>정답</summary>
같은 weight을 가진 간선이 여러 개 있을 때 서로 다른 MST가 존재할 수 있음. 각 경우에 대해 weight 합이 최소이면서 모든 정점을 연결하는 Tree를 찾으면 됨.
</details>

---

### Q4. V-1개 간선
**입력 그래프 G에 V개 정점이 있다면, Spanning Tree는 반드시 V-1개 간선을 포함한다. Why?**

<details>
<summary>정답</summary>
Tree의 성질:
- V개 정점을 가진 Tree는 항상 V-1개의 간선을 가짐
- V-1개보다 적으면 연결되지 않음 (disconnected)
- V-1개보다 많으면 cycle이 생김

따라서 Spanning Tree (Tree이면서 모든 V개 정점 포함)는 정확히 V-1개 간선 포함
</details>

---

### Q5. Crossing Edge 표시
**아래 3가지 partition에 대한 crossing edge를 표시해 보시오.**

<details>
<summary>정답</summary>
Crossing edge: partition 내부 정점과 외부 정점을 연결하는 간선
각 partition에 대해 한 쪽 끝점이 partition 안에, 다른 끝점이 바깥에 있는 모든 간선이 crossing edge
</details>

---

### Q6. Crossing Edge와 MST
**어떤 partition에 대해서도 crossing edge 중 최소 하나는 MST에 포함됨을 확인해 보시오.**

<details>
<summary>정답</summary>
MST는 모든 정점을 연결해야 하므로, 어떤 partition을 잡더라도 그 partition과 나머지를 연결하는 간선이 최소 하나는 있어야 함. 그 간선이 바로 crossing edge 중 하나.
</details>

---

### Q7. Crossing Edge 미선택 시
**각 partitioning에 대한 crossing edge를 모두 선택하지 않았다면, 선택한 간선 만으로는 MST가 될 수 없음을 확인해 보시오.**

<details>
<summary>정답</summary>
Crossing edge를 하나도 선택하지 않으면 partition 내부와 외부가 연결되지 않음. 따라서 모든 정점을 연결하는 Tree가 될 수 없으므로 MST가 아님.
</details>

---

### Q8. 최소 Weight Crossing Edge
**어떤 partition에 대해서도 crossing edge 중 weight 가장 작은 간선은 반드시 MST에 포함됨을 확인해 보시오.**

<details>
<summary>정답</summary>
Cut Property: 어떤 partition(cut)에 대해서도 최소 weight crossing edge는 반드시 MST에 포함됨.

증명 (귀류법): 만약 최소 weight crossing edge e가 MST에 없다고 가정하면:
- MST에는 다른 crossing edge e'가 있어야 함 (연결 위해)
- e를 MST에 추가하면 cycle 생성
- 이 cycle에서 e' 제거하면 여전히 Tree이고, weight 합이 더 작음
- 이는 MST의 정의에 모순
</details>

---

### Q9. Partition의 최소 Weight Crossing Edge
**partition {2, 3, 6}에서 Weight 최소인 crossing edge는?**

<details>
<summary>정답</summary>
partition {2, 3, 6}과 나머지 정점들을 연결하는 모든 간선 중 weight이 가장 작은 간선을 찾으면 됨.
</details>

---

## Part 2: Greedy MST & Kruskal (pp.31-60)

### Q10. Greedy MST 적용
**아래 그래프에 Greedy MST algorithm을 적용해 MST를 찾아보시오.**

<details>
<summary>정답</summary>
Greedy MST Algorithm:
1. 아무 간선 포함 않은 상태에서 시작 (MST = [])
2. 아직 서로 연결 안 한 partition 찾기
3. Crossing edge 중 weight 가장 작은 간선을 MST에 포함
4. 총 V-1개 간선 포함하면 종료
</details>

---

### Q11. Cycle 방지 조건
**왜 'cycle 만들지 않는 간선' 조건이 필요한가?**

<details>
<summary>정답</summary>
Tree의 정의: connected & acyclic (연결되면서 cycle 없음)
- Cycle이 있으면 Tree가 아님
- MST는 Spanning "Tree"이므로 cycle이 있으면 안 됨
- 따라서 간선 추가 시 cycle을 만드는 간선은 제외해야 함
</details>

---

### Q12. Kruskal과 Greedy MST
**Kruskal's Algorithm은 Greedy MST에 포함된다. 따라서 MST를 만들어 낸다. Why?**

<details>
<summary>정답</summary>
Kruskal's Algorithm:
1. 모든 간선을 weight 오름차순으로 정렬
2. 가장 작은 weight 간선부터 확인
3. Cycle을 만들지 않으면 MST에 추가
4. V-1개 간선 포함하면 종료

이는 Greedy MST의 한 형태:
- "아직 연결 안 된 partition" = 서로 다른 connected component
- "최소 weight crossing edge" = 정렬된 간선 중 cycle 안 만드는 첫 번째 간선
</details>

---

### Q13. DFS Cycle 탐지 비용
**지금까지 MST에 포함한 정점이 V개, 간선이 E개라면 DFS로 cycle 탐지하는데 걸리는 시간은?**

<details>
<summary>정답</summary>
O(V + E)

DFS는 모든 정점과 간선을 한 번씩 방문하므로 V + E에 비례하는 시간이 걸림.
</details>

---

### Q14. Union-Find로 Cycle 탐지
**간선 1-5 추가하면 cycle 생기는지 알고 싶다. 어떤 명령 쓰면 될까?**

<details>
<summary>정답</summary>
`uf.connected(1, 5)`

- 만약 True 반환: 이미 같은 component에 있으므로 간선 추가 시 cycle 생성
- 만약 False 반환: 다른 component이므로 간선 추가해도 cycle 안 생김

Union-Find의 connected 연산은 O(log V) 또는 amortized O(α(V))로 DFS보다 훨씬 효율적
</details>

---

### Q15. Kruskal 알고리즘 비용
**Highlight한 부분 각각의 비용을 생각해 보자.**

<details>
<summary>정답</summary>
Kruskal's Algorithm 비용 분석:
- 간선 정렬: O(E log E)
- PQ에서 간선 꺼내기: O(log E) × E번 = O(E log E)
- Union-Find connected 확인: O(log V) × E번 = O(E log V)
- Union-Find union 수행: O(log V) × V번 = O(V log V)

총 비용: O(E log E) ≈ O(E log V) (E ≤ V² 이므로 log E ≤ 2 log V)
</details>

---

### Q16. MST 불변성
**다음 중 그래프 G의 MST를 (그대로) 구하는 경우는?**

<details>
<summary>정답</summary>
모든 간선의 weight에 같은 양수를 더하거나, 같은 양수를 곱하면 MST는 변하지 않음.
- 모든 간선에 +k: 상대적 크기 관계 유지 → MST 동일
- 모든 간선에 ×k (k > 0): 상대적 크기 관계 유지 → MST 동일

하지만 일부 간선만 변경하면 MST가 달라질 수 있음.
</details>

---

### Q17. Prim과 Greedy MST
**Prim's Algorithm은 Greedy MST에 포함된다. 따라서 MST를 만들어 낸다. Why?**

<details>
<summary>정답</summary>
Prim's Algorithm:
1. 정점 0에서 시작 (MST = {0})
2. 현재 MST와 나머지 정점 연결하는 간선 중 최소 weight 간선 선택
3. 해당 간선과 새 정점을 MST에 추가
4. V-1개 간선 포함하면 종료

이는 Greedy MST의 한 형태:
- partition = 현재까지 MST에 포함된 정점들
- 최소 weight crossing edge = MST 밖으로 향하는 간선 중 최소 weight
</details>

---

## Part 3: Prim's Algorithm (pp.61-90)

### Q18. 최소 Weight 간선 효율적 탐색
**'두 partition 연결하는 crossing edge 중 최소 weight 간선'을 어떻게 효율적으로 찾을까?**

<details>
<summary>정답</summary>
**방법 1: 모든 간선 확인** → O(E)

**방법 2: minPQ 활용** → O(log E)
- PQ에 crossing edge들을 저장
- 새 정점 추가 시 인접한 외부 간선을 PQ에 추가
- PQ에서 최소 weight 간선을 O(log E)에 추출
</details>

---

### Q19. PQ에서 내부 간선이 나오는 이유
**MST에 6번째로 포함하기 위해 PQ에서 pop한 간선은 포함 불가인 경우가 많았다. PQ에 추가할 때는 MST 외부로 연결되는 간선만 포함했는데, pop할 때는 왜 내부로 연결되는 간선도 나올 수 있는가?**

<details>
<summary>정답</summary>
PQ에 간선을 추가할 당시에는 외부로 연결되는 간선이었지만, 이후 다른 간선들이 먼저 선택되면서 그 "외부" 정점이 MST에 포함될 수 있음.

예: 간선 1-3을 PQ에 추가할 때는 정점 3이 외부였지만, 이후 간선 2-3이 먼저 선택되어 정점 3이 MST에 포함되면, 나중에 1-3을 pop할 때는 이미 내부 간선이 됨.

이것이 "Lazy" 버전이라 불리는 이유 - 불필요한 간선을 미리 제거하지 않고 pop할 때 검사함.
</details>

---

### Q20. Prim Lazy - PQ 상태
**다음 그래프에 Prim의 알고리즘을 적용해 간선 0-7, 1-7, 0-2를 추가했다. 0-2를 추가한 후에는 PQ에 어떤 key 값이 들어있는가?**

<details>
<summary>정답</summary>
0.17 0.28 0.29 0.32 0.34 0.36 0.37 0.38 0.40 0.58

설명:
- 정점 0, 7, 1, 2가 MST에 포함됨
- 이들과 인접한 모든 외부 간선이 PQ에 있음
- 내부 간선(이미 양쪽 정점이 MST에 있는 간선)도 아직 제거되지 않고 남아있을 수 있음 (Lazy)
</details>

---

### Q21. Prim Lazy vs Eager 비교
**Prim's Algorithm Lazy Version과 Eager Version의 차이점은?**

<details>
<summary>정답</summary>
**Lazy Version:**
- PQ에 MST 외부로 향하는 모든 간선 저장
- 내부 간선도 PQ에 남아있다가 pop 시 검사
- PQ 크기: ~E개 간선
- 시간복잡도: O(E log E)

**Eager Version:**
- 각 외부 정점별로 최소 weight 간선 하나씩만 저장
- 더 작은 간선 발견 시 decreaseKey로 교체
- PQ 크기: ~V개 정점
- 시간복잡도: O(E log V)

Eager가 더 효율적 (V << E일 때)
</details>

---

## Part 4: Prim Eager Version (pp.91-108)

### Q22. Prim Eager - Indexed minPQ
**다음 그래프에 Prim's Algorithm Eager Version을 적용해 간선 0-7, 7-1, 0-2를 추가했다. Indexed minPQ에 어떤 key 값이 들어있는가?**

<details>
<summary>정답</summary>
| 정점 (index) | PQ에 저장된 간선 (key) |
|-------------|---------------------|
| 3 | 2-3 (0.17) |
| 4 | 4-7 (0.37) |
| 5 | 5-7 (0.28) |
| 6 | 2-6 (0.40) |

Eager Version에서는:
- MST에 포함되지 않은 각 정점에 대해
- 현재 MST에서 해당 정점으로 가는 최소 weight 간선 하나만 저장
- 정점 0, 7, 1, 2는 이미 MST에 포함되어 PQ에 없음
</details>

---

### Q23. Indexed minPQ 성능
**Indexed minPQ 활용 시 각 연산의 비용과 횟수는?**

<details>
<summary>정답</summary>
| Operation | 1회 비용 | 필요한 횟수 |
|-----------|--------|----------|
| PQ, delete min | ~log V | ~V |
| PQ, insert | ~log V | ~V |
| PQ, decreaseKey | ~log V | ~E |
| included[v] 확인 | ~1 | ~E |
| included[v] 변경 | ~1 | ~V |

총 시간복잡도: O((V + E) log V) = O(E log V)
</details>

---

### Q24. Prim Lazy에서 PQ를 쓰는 이유
**Prim Lazy Version에서 간선을 정렬하는 대신 PQ에 저장해 꺼내 쓰는 이유는?**

<details>
<summary>정답</summary>
1. 최소 weight 간선 후보가 알고리즘 진행에 따라 계속 추가됨
2. 전체 간선이 아닌 현재 MST에서 외부로 나가는 간선만 후보
3. 원소가 계속 추가되는 상황에서 최소 원소를 효율적으로 꺼내려면 PQ가 유리

반면 Kruskal은:
- 항상 전체 간선이 후보
- 새로운 후보 추가 없음
- 따라서 정렬이나 PQ나 비슷한 비용
</details>

---

### Q25. Eager Version에서 decreaseKey가 필요한 이유
**Eager Version에서 decreaseKey 연산이 필요한 이유는?**

<details>
<summary>정답</summary>
새 정점 w를 MST에 추가할 때, w와 인접한 외부 정점 x에 대해:
- x에 대한 간선이 이미 PQ에 있을 수 있음
- 이전에 저장된 간선보다 w-x 간선의 weight이 더 작을 수 있음
- 이 경우 기존 간선을 더 작은 w-x로 교체해야 함
- 이것이 decreaseKey 연산

예: 정점 3에 대해 처음에 1-3(0.29)이 저장되어 있다가, 정점 2 추가 후 2-3(0.17)으로 교체
</details>

---

## Part 5: 코드 구현 관련

### Q26. mstPrimEager 구현
**Prim's Algorithm Eager Version의 핵심 구현 로직을 설명하시오.**

<details>
<summary>정답</summary>

```python
def mstPrimEager(g):
    def include(v):
        included[v] = True
        for e in g.adj[v]:
            x = e.other(v)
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

    while len(edgesInMST) < g.V - 1:
        e, w = pq.delMin()
        edgesInMST.append(e)
        weightSum += e.weight
        include(w)

    return edgesInMST, weightSum
```
</details>

---

## 핵심 개념 정리

| 개념 | 설명 |
|------|------|
| MST | Minimum Spanning Tree, Weight 합이 최소인 Spanning Tree |
| Spanning Tree | G의 subgraph 중 Tree(connected & acyclic)이며 모든 정점 포함 |
| Partition (Cut) | G의 정점 중 일부로 이루어진 부분집합 |
| Crossing Edge | Partition과 나머지 정점을 연결하는 간선 |
| Cut Property | 어떤 cut의 최소 weight crossing edge는 반드시 MST에 포함 |
| Greedy MST | 연결 안 된 partition의 최소 weight crossing edge를 반복 선택 |
| Kruskal | 간선 weight 오름차순으로 cycle 안 만드는 간선 추가, Union-Find 사용 |
| Prim Lazy | 정점 0에서 시작, 모든 crossing edge를 PQ에 저장 |
| Prim Eager | 각 외부 정점별 최소 weight 간선만 Indexed minPQ에 저장 |

## 시간 복잡도 비교

| 알고리즘 | 시간 복잡도 |
|---------|-----------|
| Kruskal | O(E log E) ≈ O(E log V) |
| Prim Lazy | O(E log E) |
| Prim Eager | O(E log V) |

※ 일반적으로 V << E이므로 Prim Eager가 가장 효율적
