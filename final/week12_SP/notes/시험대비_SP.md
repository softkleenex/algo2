# Shortest Path (최단 경로) 시험 대비 정리

## 📋 목차
1. [핵심 개념 요약](#1-핵심-개념-요약)
2. [DirectedEdge와 EdgeWeightedDigraph](#2-directededge와-edgeweighteddigraph)
3. [Edge Relaxation](#3-edge-relaxation)
4. [distTo[]와 edgeTo[] 테이블](#4-distto와-edgeto-테이블)
5. [Dijkstra 알고리즘](#5-dijkstra-알고리즘)
6. [Acyclic SP 알고리즘](#6-acyclic-sp-알고리즘)
7. [Bellman-Ford 알고리즘](#7-bellman-ford-알고리즘)
8. [필수 퀴즈 문제 6개](#8-필수-퀴즈-문제-6개)

---

## 1. 핵심 개념 요약

### 1.1 최단 경로 문제란?
**정의**: 가중치 방향 그래프에서 출발점(source)에서 목적지까지 간선 가중치 합이 최소인 경로를 찾는 문제

**핵심 용어**:
- **경로의 길이**: 경로에 포함된 간선 가중치의 총합
- **최단 경로(Shortest Path)**: 모든 가능한 경로 중 길이가 최소인 경로
- **SPT(Shortest Path Tree)**: 출발점에서 모든 정점까지의 최단 경로를 포함하는 트리

### 1.2 알고리즘 선택 가이드

| 그래프 특성 | 알고리즘 | 시간복잡도 | 특징 |
|-------------|----------|------------|------|
| 양수 가중치만 | **Dijkstra** | O(E log V) | Greedy, 가장 효율적 |
| DAG (사이클 없음) | **AcyclicSP** | O(V + E) | 가장 빠름, 음수 허용 |
| 음수 가중치 포함 | **Bellman-Ford** | O(VE) | 음수 사이클 탐지 가능 |

---

## 2. DirectedEdge와 EdgeWeightedDigraph

### 2.1 DirectedEdge 클래스

**핵심**: v → w 방향의 간선 (v: 출발, w: 도착)

```python
class DirectedEdge:
    def __init__(self, v, w, weight):
        self.v = v        # 출발 정점 (from)
        self.w = w        # 도착 정점 (to)
        self.weight = weight

    def __lt__(self, other):  # 가중치로 비교
        return self.weight < other.weight

    def __str__(self):
        return f"{self.v}->{self.w} ({self.weight})"
```

**중요 포인트**:
- `v`: 간선이 **나가는** 정점 (출발점)
- `w`: 간선이 **들어오는** 정점 (도착점)
- 비교 연산(`<`, `>`): 가중치 기준으로 비교
- 방향성: 항상 v → w 방향 유지 (Edge 클래스와 다름!)

### 2.2 EdgeWeightedDigraph 클래스

```python
class EdgeWeightedDigraph:
    def __init__(self, V):
        self.V = V  # 정점 개수
        self.E = 0  # 간선 개수
        self.adj = [[] for _ in range(V)]  # 인접 리스트
        self.edges = []  # 모든 간선 저장

    def addEdge(self, v, w, weight):
        e = DirectedEdge(v, w, weight)
        self.adj[v].append(e)  # v에서 나가는 간선만 저장!
        self.edges.append(e)
        self.E += 1
```

**핵심**:
- `adj[v]`: 정점 v에서 **나가는** 모든 DirectedEdge 객체 저장
- 방향 그래프이므로 adj[v]에만 추가 (adj[w]에는 추가하지 않음)

---

## 3. Edge Relaxation

### 3.1 Relaxation의 의미

**Edge Relaxation**: 간선 v→w를 사용하여 w까지의 경로를 더 짧게 만들 수 있는지 확인하고 갱신하는 과정

```python
def relax(e):  # e는 간선 v→w
    if distTo[w] > distTo[v] + e.weight:
        distTo[w] = distTo[v] + e.weight
        edgeTo[w] = e
```

**동작 원리**:
1. 현재까지 알려진 w까지의 거리: `distTo[w]`
2. v를 거쳐 w로 가는 거리: `distTo[v] + weight(v→w)`
3. 후자가 더 짧으면 갱신 (완화)

### 3.2 Optimality Condition

**정리**: 다음 조건이 모든 간선에 대해 성립하면 최단 경로가 확정된 것

```
distTo[w] ≤ distTo[v] + weight(v→w)  (모든 간선 v→w에 대해)
```

**의미**: 더 이상 어떤 간선으로도 relaxation이 불가능하면 최적해

---

## 4. distTo[]와 edgeTo[] 테이블

### 4.1 배열의 의미

```python
distTo[v] = s에서 v까지의 최단 거리
edgeTo[v] = v로 가는 최단 경로의 마지막 간선
```

### 4.2 경로 복원 방법

```python
def pathTo(self, v):
    path = []
    e = self.edgeTo[v]
    while e != None:
        path.append(e)
        e = self.edgeTo[e.v]  # 이전 간선으로 역추적
    path.reverse()  # 순서 뒤집기
    return path
```

**예시**:
| v | distTo[v] | edgeTo[v] |
|---|-----------|-----------|
| 0 | 0 | None |
| 1 | 3 | 0→1 |
| 2 | 7 | 1→2 |
| 3 | 10 | 4→3 |
| 4 | 9 | 0→4 |

정점 2까지의 경로 복원:
1. edgeTo[2] = 1→2
2. edgeTo[1] = 0→1
3. 역순으로 뒤집기: **0→1→2** (거리 7)

---

## 5. Dijkstra 알고리즘

### 5.1 핵심 아이디어

**Greedy 전략**: 매 단계마다 가장 가까운 미방문 정점을 선택하여 확정

**특징**:
- 양수 가중치만 허용
- 한 번 확정된 정점은 다시 처리하지 않음
- IndexMinPQ를 사용하여 효율성 향상

### 5.2 알고리즘 구조

```python
class DijkstraSP(SP):
    def __init__(self, g, s):
        super().__init__(g, s)
        self.pq = IndexMinPQ(g.V)
        self.pq.insert(s, 0)  # (정점, 거리)
        self.closed = [False] * g.V

        while not self.pq.isEmpty():
            dist, v = self.pq.delMin()  # 가장 가까운 정점 선택
            self.closed[v] = True       # 확정

            for e in self.g.adj[v]:
                if not self.closed[e.w]:
                    self.relax(e)

    def relax(self, e):
        if self.distTo[e.w] > self.distTo[e.v] + e.weight:
            self.distTo[e.w] = self.distTo[e.v] + e.weight
            self.edgeTo[e.w] = e

            if self.pq.contains(e.w):
                self.pq.decreaseKey(e.w, self.distTo[e.w])
            else:
                self.pq.insert(e.w, self.distTo[e.w])
```

### 5.3 IndexMinPQ의 역할

**일반 PQ의 문제점**:
- 거리가 갱신될 때 기존 항목을 찾을 수 없음
- 같은 정점이 여러 번 삽입될 수 있음

**IndexMinPQ의 장점**:
1. `contains(v)`: 정점 v가 PQ에 있는지 O(1)에 확인
2. `decreaseKey(v, newDist)`: 정점 v의 거리를 O(log V)에 갱신
3. 중복 방지: 같은 정점이 여러 번 들어가지 않음

**핵심 메서드**:
```python
insert(index, key)        # 정점 index를 거리 key로 삽입
decreaseKey(index, key)   # 정점 index의 거리를 key로 감소
delMin()                  # 최소 거리 정점 추출
```

### 5.4 시간복잡도

**Binary Heap 사용**:
- V개 정점 `delMin()`: V × O(log V)
- E개 간선 relaxation + `insert/decreaseKey`: E × O(log V)
- **총 시간복잡도**: **O(E log V)**

### 5.5 음수 가중치에서 실패하는 이유

**핵심**: Dijkstra는 "확정된 정점의 거리는 변하지 않는다"고 가정

**문제점**:
- 음수 가중치가 있으면 나중에 더 짧은 경로 발견 가능
- Greedy 선택이 최적이 아닐 수 있음

**반례**:
```
    0 ──(1)──> 1 ──(1)──> 2
    │                      │
   (10)                 (-15)
    │                      │
    └──────────> 3 <───────┘

1. 0 확정: distTo = [0, ∞, ∞, ∞]
2. 1 선택 (거리 1): distTo = [0, 1, ∞, 10]
3. 2 선택 (거리 2): distTo = [0, 1, 2, 10]
4. 3이 이미 확정되면: 2→3 간선(-15)을 사용할 수 없음
   실제 최단 경로: 0→1→2→3 (거리 -13)
```

---

## 6. Acyclic SP 알고리즘

### 6.1 DAG에서만 가능한 이유

**DAG (Directed Acyclic Graph)**:
- 방향 그래프 + 사이클 없음
- 위상 정렬(Topological Sort) 가능

**핵심 통찰**:
- 위상 정렬 순서로 정점 처리
- 각 정점 v로 들어오는 모든 간선의 출발점이 이미 처리됨
- 따라서 v에 대한 relaxation이 한 번에 완료
- 재방문 불필요

### 6.2 알고리즘 구조

```python
class AcyclicSP(SP):
    def __init__(self, g, s):
        super().__init__(g, s)
        tpOrder = topologicalSortWithCycleDetection(g)
        assert(tpOrder != None)  # 사이클 없음 확인

        for v in tpOrder:
            for e in self.g.adj[v]:
                self.relax(e)
```

**동작 순서**:
1. 위상 정렬 수행: O(V + E)
2. 위상 정렬 순서대로 각 정점 방문
3. 각 정점에서 나가는 모든 간선 relaxation

### 6.3 시간복잡도

**최고의 효율성**:
- 위상 정렬: O(V + E)
- 각 정점 1번씩 방문: O(V)
- 각 간선 1번씩 relaxation: O(E)
- **총 시간복잡도**: **O(V + E)** ← 가장 빠름!

**비교**:
- Dijkstra: O(E log V)
- Bellman-Ford: O(VE)
- **Acyclic SP: O(V + E)** ← 우선순위 큐 불필요

### 6.4 음수 가중치 허용 이유

**핵심**: 사이클이 없으므로 음수 사이클 불가능

**동작 원리**:
1. 사이클 없음 → 음수 사이클 불가능
2. 위상 정렬 순서 → 각 정점이 정확히 1번만 처리
3. 모든 incoming edge 고려 → 음수 간선도 올바르게 반영

### 6.5 최장 경로로의 변환

**방법**: 모든 간선 가중치를 음수로 변환

```python
# 최장 경로 찾기
negatedGraph = g.negate()  # 가중치 × (-1)
sp = AcyclicSP(negatedGraph, s)
longestDist = -sp.distTo[v]  # 다시 양수로
```

**응용**:
- Critical Path Method (CPM)
- 프로젝트 스케줄링
- 병렬 작업 최적화

---

## 7. Bellman-Ford 알고리즘

### 7.1 핵심 아이디어

**동적 프로그래밍 방식**: 모든 간선을 반복적으로 relaxation

**특징**:
- 음수 가중치 허용
- 음수 사이클 탐지 가능
- 가장 범용적

### 7.2 알고리즘 구조 (SPFA 최적화 버전)

```python
class BellmanFordSP(SP):
    def __init__(self, g, s):
        super().__init__(g, s)
        self.q = deque(maxlen=g.V)
        self.onQ = [False] * g.V

        self.q.append(s)
        self.onQ[s] = True

        while len(self.q) > 0:
            v = self.q.popleft()
            self.onQ[v] = False

            for e in self.g.adj[v]:
                self.relax(e)

    def relax(self, e):
        if self.distTo[e.w] > self.distTo[e.v] + e.weight:
            self.distTo[e.w] = self.distTo[e.v] + e.weight
            self.edgeTo[e.w] = e

            if not self.onQ[e.w]:  # 중복 방지
                self.q.append(e.w)
                self.onQ[e.w] = True
```

### 7.3 V-1번 반복의 의미

**정리**: 음수 사이클이 없는 그래프에서, 최단 경로는 최대 V-1개의 간선 포함

**원리**:
- k번 반복 후 → s에서 간선 k개 이하인 최단 경로 확정
- V-1번 반복 후 → 모든 최단 경로 확정

### 7.4 음수 사이클 탐지

**방법**: V-1번 반복 후 추가로 relaxation 시도

```python
# V-1번 반복 후
for each edge v→w:
    if distTo[w] > distTo[v] + weight(v→w):
        return "음수 사이클 존재"
```

**의미**: 더 이상 relaxation이 불가능해야 정상

### 7.5 시간복잡도

**일반 Bellman-Ford**:
- V-1번 반복 × E개 간선: **O(VE)**

**SPFA (큐 기반 최적화)**:
- 최악: O(VE)
- 평균: O(E) ~ O(V+E) (실전에서 훨씬 빠름)

---

## 8. 필수 퀴즈 문제 6개

### 문제 1: DirectedEdge 클래스 ⭐️⭐️⭐️

**문제**:
```python
e1 = DirectedEdge(1, 2, 24)
e2 = DirectedEdge(4, 3, 10)
print(e1.w, e1.v)
print(e2)
print(e1 < e2)
```

**정답**:
```
2 1
4->3 (10)
False
```

**해설**:
- `e1.w = 2`: 도착 정점 (간선이 들어오는 정점)
- `e1.v = 1`: 출발 정점 (간선이 나가는 정점)
- `e2`: 4에서 3으로 가는 간선, 가중치 10
- `e1 < e2`: 24 < 10? → False (가중치 비교)

**핵심**: DirectedEdge에서 v는 출발, w는 도착 정점!

---

### 문제 2: EdgeWeightedDigraph adj[] ⭐️⭐️

**문제**:
```python
g8a = EdgeWeightedDigraph.fromFile("wdigraph8a.txt")
print(g8a.adj[5])
```

**정답**:
```
[5->2 (1.0), 5->6 (13.0)]
```

**해설**:
- `adj[5]`: 정점 5에서 **나가는** 모든 DirectedEdge 객체
- 5→2 (가중치 1.0)
- 5→6 (가중치 13.0)
- 방향 그래프이므로 5로 들어오는 간선은 포함되지 않음

**핵심**: adj[v]에는 정점 v에서 나가는 간선만 저장!

---

### 문제 3: distTo[], edgeTo[] 테이블 ⭐️⭐️⭐️

**문제**:

다음 테이블이 주어졌을 때:

| v | distTo[v] | edgeTo[v] |
|---|-----------|-----------|
| 0 | 0 | None |
| 1 | 3 | 0→1 |
| 2 | 7 | 1→2 |
| 3 | 10 | 4→3 |
| 4 | 9 | 0→4 |

정점 2까지의 최단거리와 경로는?

**정답**:
- 최단거리: **7**
- 경로: **0→1→2**

**해설**:
1. 최단거리: `distTo[2] = 7`
2. 경로 복원:
   - edgeTo[2] = 1→2 (정점 2로 들어오는 마지막 간선)
   - edgeTo[1] = 0→1 (정점 1로 들어오는 마지막 간선)
   - edgeTo[0] = None (출발점)
3. 역추적 결과: 0→1→2

**핵심**: edgeTo를 역추적하여 경로 복원!

---

### 문제 4: relax() 연산 ⭐️⭐️⭐️

**문제**:

다음 테이블 상태에서:

| v | distTo[v] | edgeTo[v] |
|---|-----------|-----------|
| 0 | 0 | None |
| 1 | 3 | 0→1 |
| 2 | 8 | 0→2 |
| 3 | ∞ | None |
| 4 | ∞ | None |

`relax(4→3)` 연산을 수행하면 어떻게 되는가?

**정답**:
**변하지 않음**

**해설**:
```python
# relax(4→3) 동작
if distTo[3] > distTo[4] + weight(4→3):
    # ∞ > ∞ + weight(4→3)?
    # ∞ > ∞ → False
    # 조건 불만족, 갱신하지 않음
```

**핵심**:
- distTo[4] = ∞이므로 ∞ + weight는 여전히 ∞
- 기존 distTo[3]보다 짧지 않으므로 relaxation 실패
- distTo[4]가 유한한 값이 되어야 relaxation 가능

---

### 문제 5: Dijkstra의 IndexMinPQ 사용 ⭐️⭐️⭐️

**문제**:
```python
minPQ.insert(7, 32)
minPQ.decreaseKey(7, 26)
```

이 두 명령의 의미는?

**정답**:
정점 7까지 갈 수 있는 길이 32인 경로를 발견하였다가, 길이 26인 더 짧은 경로를 발견함

**해설**:
1. `insert(7, 32)`:
   - 정점 7 (index)
   - 거리 32 (key)
   - 의미: 정점 7까지 거리 32인 경로 발견

2. `decreaseKey(7, 26)`:
   - 정점 7의 거리를 26으로 감소
   - 의미: 더 짧은 경로 (거리 26) 발견

**핵심**:
- 왼쪽 파라미터: index (정점 번호)
- 오른쪽 파라미터: key (거리)
- IndexMinPQ는 정점 번호로 접근하여 거리 갱신 가능

---

### 문제 6: Topological Order ⭐️⭐️⭐️

**문제**:

다음 topological order가 주어졌을 때:
```
[3, 6, 0, 5, 2, 1, 4]
```

이 그래프에서 **나올 수 없는** 경로는?
1. 3→6
2. 6→0
3. 2→6
4. 5→1

**정답**:
**3. 2→6**

**해설**:
- Topological order의 의미: 간선 u→v가 있으면 u가 v보다 앞에 위치
- 순서: 3, 6, 0, 5, 2, 1, 4

검증:
1. 3→6: 3이 6보다 앞 ✓ (가능)
2. 6→0: 6이 0보다 앞 ✓ (가능)
3. 2→6: 2가 6보다 **뒤** ✗ (불가능)
4. 5→1: 5가 1보다 앞 ✓ (가능)

**핵심**:
- 간선 u→v가 존재하려면 topological order에서 u가 v보다 앞에 있어야 함
- 2→6 간선은 순서에 위배 (6이 2보다 앞에 있음)

---

## 9. 시험 준비 체크리스트

### 핵심 개념 이해
- [ ] DirectedEdge에서 v(출발), w(도착) 구분
- [ ] adj[v]에는 v에서 나가는 간선만 저장됨을 이해
- [ ] Edge Relaxation의 동작 원리 이해
- [ ] distTo[], edgeTo[]로 경로 복원 방법 숙지

### 알고리즘 이해
- [ ] Dijkstra: 양수 가중치, O(E log V), Greedy
- [ ] AcyclicSP: DAG, O(V+E), 가장 빠름, 음수 허용
- [ ] Bellman-Ford: 음수 허용, O(VE), 사이클 탐지

### IndexMinPQ 이해
- [ ] insert(index, key): 정점과 거리 삽입
- [ ] decreaseKey(index, key): 거리 갱신
- [ ] contains(index): 정점 존재 여부 확인

### Topological Order
- [ ] 간선 u→v가 있으면 topological order에서 u가 v보다 앞
- [ ] DAG에서만 topological sort 가능
- [ ] Acyclic SP는 topological order로 relaxation

---

## 10. 추가 학습 자료

### 코드 참고
- DirectedWeightedGraph.py의 각 클래스 구현 복습
- 특히 relax() 메서드 동작 이해

### 실습 문제
1. 주어진 그래프에서 손으로 Dijkstra 실행
2. distTo[], edgeTo[] 테이블 작성 연습
3. topological order 직접 그려보기

### 시간복잡도 암기
- Dijkstra: **O(E log V)**
- AcyclicSP: **O(V + E)**
- Bellman-Ford: **O(VE)**

---

**Good Luck! 시험 화이팅!** 🍀
