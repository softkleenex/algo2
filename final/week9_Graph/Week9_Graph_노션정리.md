# Week 9: Graph (그래프)

> DFS, BFS, Connected Components, Topological Sort, SCC

---

## 📚 목차
1. [핵심 개념](#핵심-개념)
2. [알고리즘 비교](#알고리즘-비교)
3. [코드 구현](#코드-구현)
4. [퀴즈 문제](#퀴즈-문제)

---


## 핵심 개념

# 그래프 이론 정리 - 기말고사 대비

## 목차
1. [그래프 기본 개념](#1-그래프-기본-개념)
2. [DFS (깊이 우선 탐색)](#2-dfs-깊이-우선-탐색)
3. [BFS (너비 우선 탐색)](#3-bfs-너비-우선-탐색)
4. [Connected Components (연결 요소)](#4-connected-components-연결-요소)
5. [Topological Sort (위상 정렬)](#5-topological-sort-위상-정렬)
6. [SCC (강한 연결 요소)](#6-scc-강한-연결-요소)
7. [예상 시험 문제 유형](#7-예상-시험-문제-유형)

---

## 1. 그래프 기본 개념

### 1.1 그래프 정의
그래프 G = (V, E)는 정점(Vertex)의 집합 V와 간선(Edge)의 집합 E로 구성된 자료구조이다.

### 1.2 기본 용어

#### 정점 (Vertex)
- 그래프의 노드
- 데이터를 저장하는 기본 단위

#### 간선 (Edge)
- 두 정점을 연결하는 선
- 무방향 간선: v-w (양방향 이동 가능)
- 방향 간선: v→w (v에서 w로만 이동 가능)

#### 차수 (Degree)
- **무방향 그래프**: 정점에 연결된 간선의 개수
  ```python
  def degree(self, v):
      return len(self.adj[v])
  ```
- **방향 그래프**:
  - 진출 차수 (Out-degree): 정점에서 나가는 간선의 개수
  - 진입 차수 (In-degree): 정점으로 들어오는 간선의 개수
  ```python
  def outDegree(self, v):
      return len(self.adj[v])
  ```

#### 경로 (Path)
- 정점의 연속된 시퀀스 v₁, v₂, ..., vₖ
- 각 연속된 정점 쌍이 간선으로 연결되어 있어야 함
- **경로의 길이**: 경로에 포함된 간선의 개수

#### 사이클 (Cycle)
- 시작 정점과 끝 정점이 같은 경로
- 최소 하나 이상의 간선을 포함해야 함
- **Self-loop**: 정점이 자기 자신으로 가는 간선
- **Parallel edges**: 두 정점 사이에 여러 개의 간선

#### 연결성 (Connectivity)
- **무방향 그래프**: 두 정점 v, w 사이에 경로가 존재하면 연결되어 있다고 함
- **방향 그래프**:
  - v에서 w로 가는 방향 경로가 존재하면 v는 w에 도달 가능(reachable)
  - 강한 연결(Strongly connected): v와 w가 서로 도달 가능

### 1.3 그래프 표현 방법

#### 인접 행렬 (Adjacency Matrix)
V×V 크기의 2차원 배열 adj[][]를 사용

**구조**:
```
adj[v][w] = 1  (간선 v-w 또는 v→w가 존재)
adj[v][w] = 0  (간선이 존재하지 않음)
```

**장점**:
- 간선 존재 여부 확인: O(1)
- 구현이 단순함

**단점**:
- 공간 복잡도: O(V²) - 희소 그래프(sparse graph)에서 비효율적
- 정점의 모든 인접 정점 탐색: O(V) - 간선 개수와 무관하게 모든 정점 확인 필요

**적합한 경우**:
- 밀집 그래프 (Dense graph, E ≈ V²)
- 간선 존재 여부를 자주 확인해야 하는 경우

#### 인접 리스트 (Adjacency List)
각 정점마다 인접한 정점들의 리스트를 저장

**구조**:
```python
# 무방향 그래프
self.adj = [[] for _ in range(V)]
self.adj[v].append(w)  # 간선 v-w 추가
self.adj[w].append(v)  # 양방향이므로 반대도 추가

# 방향 그래프
self.adj[v].append(w)  # 간선 v→w만 추가
```

**장점**:
- 공간 복잡도: O(V + E) - 실제 간선 개수에 비례
- 정점의 모든 인접 정점 탐색: O(degree(v)) - 실제 연결된 정점만 확인
- 대부분의 실제 그래프는 희소 그래프이므로 효율적

**단점**:
- 간선 존재 여부 확인: O(degree(v)) - 리스트 탐색 필요

**적합한 경우**:
- 희소 그래프 (Sparse graph, E << V²)
- 그래프 탐색 알고리즘 (DFS, BFS 등)
- 대부분의 실용적인 경우

### 1.4 무방향 그래프 vs 방향 그래프

#### 무방향 그래프 (Undirected Graph)

**특징**:
- 간선에 방향이 없음
- v-w 간선은 양방향 이동 가능
- 인접 리스트에서 양쪽 모두 추가
  ```python
  def addEdge(self, v, w):
      self.adj[v].append(w)
      self.adj[w].append(v)
      self.E += 1
  ```

**응용**:
- 소셜 네트워크 (친구 관계)
- 도로 네트워크 (양방향 도로)
- 컴퓨터 네트워크 연결

**출력 시 중복 방지**:
```python
for v in range(self.V):
    for w in self.adj[v]:
        if v <= w:  # 각 간선을 한 번만 출력
            print(f"{v}-{w}")
```

#### 방향 그래프 (Directed Graph, Digraph)

**특징**:
- 간선에 방향이 있음
- v→w 간선은 v에서 w로만 이동 가능
- 인접 리스트에서 출발 정점에만 추가
  ```python
  def addEdge(self, v, w):
      self.adj[v].append(w)  # v→w만 추가
      self.E += 1
  ```

**응용**:
- 웹 페이지 링크
- 작업 의존성 (Task scheduling)
- 상속 관계 (Inheritance)

**역방향 그래프 (Reverse Graph)**:
모든 간선의 방향을 반대로 뒤집은 그래프
```python
def reverse(self):
    gr = Digraph(self.V)
    for v in range(self.V):
        for w in self.adj[v]:
            gr.addEdge(w, v)  # v→w를 w→v로
    return gr
```

**활용**: SCC 알고리즘에서 사용

---

## 2. DFS (깊이 우선 탐색)

### 2.1 동작 원리

DFS는 **가능한 한 깊이 탐색**한 후 더 이상 갈 곳이 없으면 되돌아가는(backtrack) 방식이다.

**핵심 아이디어**:
1. 시작 정점 v를 방문 표시
2. v의 인접 정점 중 미방문 정점 w를 하나 선택
3. w에 대해 재귀적으로 DFS 수행
4. 모든 인접 정점을 방문했으면 이전 정점으로 돌아감

### 2.2 의사코드

```
DFS(G, s):
    visited[s] = true
    for each vertex w adjacent to s:
        if not visited[w]:
            DFS(G, w)
            fromVertex[w] = s  # 경로 추적용
```

**전체 그래프 탐색** (연결 요소 찾기):
```
DFS-All(G):
    for each vertex v in G:
        if not visited[v]:
            DFS(G, v)
```

### 2.3 구현 코드

```python
class DFS:
    def __init__(self, g, s):
        def recur(v):
            self.visited[v] = True
            for w in g.adj[v]:
                if not self.visited[w]:
                    recur(w)
                    self.fromVertex[w] = v

        self.g, self.s = g, s
        self.visited = [False] * g.V
        self.fromVertex = [None] * g.V
        recur(s)
```

**경로 복원**:
```python
def pathTo(self, v):
    if not self.visited[v]:
        return None
    path = []
    while v != self.s:
        path.append(v)
        v = self.fromVertex[v]
    path.append(self.s)
    path.reverse()
    return path
```

### 2.4 시간/공간 복잡도 분석

**시간 복잡도**:
- **인접 리스트**: O(V + E)
  - 각 정점을 한 번씩 방문: O(V)
  - 각 간선을 한 번씩 확인: O(E)
  - 총: O(V + E)

- **인접 행렬**: O(V²)
  - 각 정점을 한 번씩 방문: O(V)
  - 각 정점마다 모든 정점을 확인: O(V)
  - 총: O(V²)

**공간 복잡도**: O(V)
- visited 배열: O(V)
- fromVertex 배열: O(V)
- 재귀 호출 스택: O(V) - 최악의 경우 선형 경로

### 2.5 사용하는 자료구조

#### 명시적 스택 (Explicit Stack)
```python
def DFS_iterative(g, s):
    visited = [False] * g.V
    stack = [s]

    while stack:
        v = stack.pop()
        if not visited[v]:
            visited[v] = True
            for w in g.adj[v]:
                if not visited[w]:
                    stack.append(w)
```

#### 재귀 (Recursion)
- 암묵적으로 시스템 콜 스택 사용
- 코드가 간결하고 직관적
- 구현 코드에서 사용된 방식

**스택 vs 재귀**:
- 스택: 명시적, 메모리 제어 가능
- 재귀: 암묵적, 코드 간결, Python은 재귀 깊이 제한 있음

### 2.6 응용 분야

1. **경로 찾기 (Path finding)**
   - s에서 v로 가는 경로 존재 여부 확인
   - 경로 복원

2. **연결성 확인 (Connectivity)**
   - 그래프가 연결되어 있는지 확인
   - Connected Components 찾기

3. **사이클 감지 (Cycle detection)**
   - 이미 방문한 정점을 다시 만나면 사이클 존재

4. **위상 정렬 (Topological Sort)**
   - DFS 후위 순회(postorder)의 역순

5. **강한 연결 요소 (SCC)**
   - Kosaraju-Sharir 알고리즘의 핵심

6. **미로 찾기 (Maze solving)**
   - 한 방향으로 끝까지 가본 후 막히면 되돌아옴

---

## 3. BFS (너비 우선 탐색)

### 3.1 동작 원리

BFS는 **시작 정점으로부터 거리 순서대로** 정점을 탐색한다.

**핵심 아이디어**:
1. 시작 정점 s를 큐에 삽입하고 방문 표시
2. 큐에서 정점 v를 꺼냄
3. v의 모든 미방문 인접 정점을 큐에 삽입하고 방문 표시
4. 큐가 빌 때까지 반복

**레벨별 탐색**:
- Level 0: 시작 정점 s
- Level 1: s로부터 거리 1인 정점들
- Level 2: s로부터 거리 2인 정점들
- ...

### 3.2 의사코드

```
BFS(G, s):
    queue = empty queue
    visited[s] = true
    distance[s] = 0
    enqueue(queue, s)

    while queue is not empty:
        v = dequeue(queue)
        for each vertex w adjacent to v:
            if not visited[w]:
                visited[w] = true
                distance[w] = distance[v] + 1
                fromVertex[w] = v
                enqueue(queue, w)
```

### 3.3 구현 코드

```python
from collections import deque

class BFS:
    def __init__(self, g, s):
        self.g, self.s = g, s
        self.visited = [False] * g.V
        self.fromVertex = [None] * g.V
        self.distance = [None] * g.V

        queue = deque()
        queue.append(s)
        self.visited[s] = True
        self.distance[s] = 0

        while len(queue) > 0:
            v = queue.popleft()
            for w in g.adj[v]:
                if not self.visited[w]:
                    queue.append(w)
                    self.visited[w] = True
                    self.fromVertex[w] = v
                    self.distance[w] = self.distance[v] + 1
```

### 3.4 시간/공간 복잡도 분석

**시간 복잡도**:
- **인접 리스트**: O(V + E)
  - 각 정점을 한 번씩 큐에 삽입/삭제: O(V)
  - 각 간선을 한 번씩 확인: O(E)
  - 총: O(V + E)

- **인접 행렬**: O(V²)
  - 각 정점마다 모든 정점 확인: O(V²)

**공간 복잡도**: O(V)
- visited 배열: O(V)
- fromVertex 배열: O(V)
- distance 배열: O(V)
- 큐: 최악의 경우 O(V)

### 3.5 사용하는 자료구조

#### 큐 (Queue) - FIFO
- **enqueue**: 큐의 뒤에 삽입
- **dequeue**: 큐의 앞에서 제거

```python
from collections import deque

queue = deque()
queue.append(v)      # enqueue
v = queue.popleft()  # dequeue
```

**큐가 필수인 이유**:
- 레벨별 순서 유지
- 먼저 발견한 정점을 먼저 처리 → 최단 거리 보장
- 스택을 사용하면 DFS와 동일한 동작

### 3.6 DFS와의 비교

| 특성 | DFS | BFS |
|------|-----|-----|
| **자료구조** | 스택 (재귀) | 큐 |
| **탐색 방식** | 깊이 우선 | 너비 우선 (레벨별) |
| **최단 경로** | 보장 안 함 | **보장함** |
| **시간 복잡도** | O(V + E) | O(V + E) |
| **공간 복잡도** | O(V) | O(V) |
| **메모리 사용** | 재귀 깊이에 비례 | 현재 레벨 정점 개수에 비례 |
| **구현** | 재귀로 간결 | 반복문 필요 |
| **응용** | 위상 정렬, SCC, 사이클 감지 | 최단 경로, 레벨별 처리 |

**언제 DFS를 사용할까?**
- 모든 경로를 탐색해야 할 때
- 위상 정렬, SCC 등 후위 순회가 필요할 때
- 메모리가 제한적일 때 (깊은 그래프)

**언제 BFS를 사용할까?**
- 최단 경로를 찾아야 할 때
- 레벨별 처리가 필요할 때
- 넓은 그래프에서 가까운 정점부터 탐색

### 3.7 최단 경로 보장 증명

**정리**: 무방향/방향 그래프에서 BFS는 시작 정점 s로부터 모든 도달 가능한 정점까지의 **최단 경로**를 찾는다.

**증명** (귀납법):

**Base case**:
- distance[s] = 0은 정확함 (자기 자신까지의 거리는 0)

**Inductive hypothesis**:
- 거리 k 이하인 모든 정점에 대해 distance 값이 정확하다고 가정

**Inductive step**:
- 거리 k+1인 정점 w를 고려
- w는 거리 k인 정점 v의 인접 정점
- BFS는 v를 처리할 때 w를 발견하고 distance[w] = k+1로 설정
- w까지의 더 짧은 경로가 있다면?
  - 그 경로의 마지막 간선은 거리 k 이하의 정점 x에서 w로 가는 간선
  - x는 v보다 먼저 또는 동시에 처리됨
  - x를 처리할 때 w가 이미 방문되지 않았다면 distance[w] = k+1로 설정됨
  - 모순! 따라서 더 짧은 경로는 존재하지 않음

**핵심**:
- BFS는 레벨별로 탐색하므로 거리 k인 정점은 반드시 거리 k+1인 정점보다 먼저 처리됨
- 정점을 처음 방문할 때의 거리가 최단 거리

**DFS는 왜 최단 경로를 보장 못 할까?**
- DFS는 깊이 우선이므로 먼저 발견한 경로가 최단 경로가 아닐 수 있음
- 예: s→a→b→c 경로를 먼저 탐색한 후 s→c 직접 경로를 나중에 발견

### 3.8 응용 분야

1. **최단 경로 찾기 (Unweighted graphs)**
   - 가중치 없는 그래프에서 최단 경로
   - 소셜 네트워크에서 친구 단계 계산

2. **레벨별 처리**
   - 트리의 레벨별 순회
   - 게임에서 이동 횟수 계산

3. **웹 크롤링 (Web Crawling)**
   - 시작 페이지로부터 거리 제한을 두고 탐색
   ```python
   def webCrawl(roots, maxDepth=1):
       # BFS로 웹 페이지를 깊이 제한하여 탐색
   ```

4. **Bipartite 그래프 판별**
   - 2-coloring 문제

5. **최소 이동 횟수 문제**
   - 미로 탈출 최소 이동
   - 슬라이딩 퍼즐 최소 이동

---

## 4. Connected Components (연결 요소)

### 4.1 정의 및 의미

**Connected Component (연결 요소)**:
- 무방향 그래프에서 서로 연결된 정점들의 **극대 부분집합**
- 같은 연결 요소 내의 모든 정점 쌍은 경로로 연결됨
- 서로 다른 연결 요소의 정점들은 경로로 연결되지 않음

**극대 (Maximal)**:
- 연결 요소에 정점을 더 추가하면 연결성이 깨짐
- 가능한 한 많은 정점을 포함

**예시**:
```
그래프: {0-1, 0-2, 3-4, 5-6-7}

연결 요소:
- Component 0: {0, 1, 2}
- Component 1: {3, 4}
- Component 2: {5, 6, 7}
```

**의미**:
- 네트워크의 독립적인 부분을 식별
- 소셜 네트워크에서 고립된 그룹 찾기
- 컴퓨터 네트워크에서 분리된 서브넷 찾기

### 4.2 알고리즘 동작 원리

**핵심 아이디어**:
1. 모든 정점을 순회하면서
2. 방문하지 않은 정점을 발견하면 새로운 연결 요소 시작
3. 그 정점에서 DFS를 수행하여 도달 가능한 모든 정점을 같은 연결 요소로 표시
4. 모든 정점을 방문할 때까지 반복

**알고리즘**:
```
CC(G):
    count = 0
    id = array of size V, initialized to -1

    for each vertex v in G:
        if id[v] < 0:  # not visited
            DFS(G, v, count, id)
            count++

DFS(G, v, count, id):
    id[v] = count
    for each vertex w adjacent to v:
        if id[w] < 0:
            DFS(G, w, count, id)
```

### 4.3 구현 코드

```python
class CC:
    def __init__(self, g):
        def recur(v):
            self.id[v] = self.count
            for w in g.adj[v]:
                if self.id[w] < 0:
                    recur(w)

        self.g = g
        self.id = [-1] * g.V  # -1 = not visited
        self.count = 0

        for v in range(g.V):
            if self.id[v] < 0:
                recur(v)
                self.count += 1

    def connected(self, v, w):
        return self.id[v] == self.id[w]
```

**자료구조**:
- `id[v]`: 정점 v가 속한 연결 요소의 ID (0부터 count-1까지)
- `count`: 연결 요소의 개수

**예시**:
```
그래프: 13개 정점, 간선 {0-1, 0-2, 0-5, 0-6, 3-4, 3-5, 4-5, 4-6, 7-8, 9-10, 9-11, 9-12, 11-12}

실행 결과:
count = 3
id = [0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2, 2]

연결 요소:
- Component 0: {0, 1, 2, 3, 4, 5, 6}
- Component 1: {7, 8}
- Component 2: {9, 10, 11, 12}
```

### 4.4 전처리 후 O(1) 쿼리 가능한 이유

**전처리 (Preprocessing)**:
- CC 생성자에서 전체 그래프를 DFS로 탐색
- 시간 복잡도: O(V + E)
- 각 정점에 연결 요소 ID를 부여

**쿼리 (Query)**:
```python
def connected(self, v, w):
    return self.id[v] == self.id[w]  # O(1)
```

**O(1)인 이유**:
1. id 배열은 이미 계산되어 있음
2. 두 정점의 ID를 비교하는 것은 배열 접근 2회와 비교 1회
3. 배열 접근과 비교는 모두 상수 시간 O(1)

**전처리 vs 쿼리마다 DFS**:

| 방법 | 전처리 시간 | 쿼리 시간 | 총 시간 (Q개 쿼리) |
|------|------------|-----------|------------------|
| DFS 매번 | 없음 | O(V + E) | O(Q(V + E)) |
| CC 전처리 | O(V + E) | O(1) | O(V + E + Q) |

**장점**:
- 쿼리가 많은 경우 (Q >> 1) 압도적으로 효율적
- 쿼리가 1개라도 O(V + E)로 DFS와 동일

**실용적 의미**:
- 그래프가 변경되지 않는 경우 전처리 한 번으로 무한히 쿼리 가능
- 소셜 네트워크 분석, 네트워크 연결성 확인 등에 매우 유용

---

## 5. Topological Sort (위상 정렬)

### 5.1 DAG 정의

**DAG (Directed Acyclic Graph)**:
- 방향 그래프이면서 사이클이 없는 그래프
- "Directed Acyclic Graph"의 약자

**특징**:
- 모든 간선이 방향을 가짐
- 어떤 정점에서 시작해도 자기 자신으로 돌아오는 경로가 없음

**응용**:
- 작업 스케줄링 (Task scheduling)
- 선수과목 체계 (Prerequisite system)
- 빌드 시스템 (Build dependencies)
- 프로젝트 계획 (Project planning)

**사이클이 있으면?**
- 위상 정렬 불가능
- 예: A → B → C → A (A를 하려면 B, B를 하려면 C, C를 하려면 A ⇒ 모순)

### 5.2 위상 정렬 정의 및 필요 조건

**위상 정렬 (Topological Sort)**:
- DAG의 모든 정점을 **선형 순서**로 나열
- 모든 간선 v→w에 대해 v가 w보다 앞에 위치

**정의**:
```
정점의 순서 v₁, v₂, ..., vₙ이 위상 정렬이다
⇔ 모든 간선 vᵢ→vⱼ에 대해 i < j
```

**필요 조건**:
1. **방향 그래프**여야 함
   - 무방향 그래프는 v-w 간선이 양방향이므로 순서를 정할 수 없음

2. **사이클이 없어야 함** (DAG)
   - 사이클이 있으면 순서를 정할 수 없음
   - 예: v→w→x→v에서 v가 w보다 앞이면서 동시에 뒤여야 하는 모순

**유일성**:
- 위상 정렬 결과는 **유일하지 않을 수 있음**
- 여러 개의 유효한 위상 정렬이 존재 가능

**예시**:
```
DAG: 0→1, 0→2, 1→3, 2→3

가능한 위상 정렬:
- [0, 1, 2, 3]
- [0, 2, 1, 3]

둘 다 유효 (0이 1,2보다 앞, 1,2가 3보다 앞)
```

### 5.3 DFS 기반 알고리즘 원리

**핵심 아이디어**:
- DFS 후위 순회(postorder)의 **역순**이 위상 정렬

**후위 순회 (Postorder)**:
- 정점 v의 모든 인접 정점을 방문한 **후**에 v를 처리
- 재귀 호출이 끝날 때 정점을 스택에 추가

**알고리즘**:
```
TopologicalSort(G):
    stack = empty stack
    visited = array of size V, all false

    for each vertex v in G:
        if not visited[v]:
            DFS-Postorder(G, v, visited, stack)

    reverse(stack)
    return stack

DFS-Postorder(G, v, visited, stack):
    visited[v] = true
    for each vertex w adjacent to v:
        if not visited[w]:
            DFS-Postorder(G, w, visited, stack)
    stack.push(v)  # 후위 순회: 모든 인접 정점 방문 후 추가
```

### 5.4 왜 후위 순회의 역순인가?

**증명**:

**목표**: 모든 간선 v→w에 대해 v가 w보다 앞에 위치함을 보이기

**경우 1**: DFS에서 v를 먼저 방문
- v 방문 → v의 인접 정점 탐색 → w 발견
- w에 대한 DFS 완료 → w가 스택에 추가됨
- v에 대한 DFS 완료 → v가 스택에 추가됨
- 결과: w가 v보다 먼저 스택에 추가됨
- 역순: v가 w보다 앞

**경우 2**: DFS에서 w를 먼저 방문
- DAG이므로 w→v 경로는 없음 (사이클이 없으므로)
- w에 대한 DFS 완료 → w가 스택에 추가됨
- 나중에 v 방문 → v에 대한 DFS 완료 → v가 스택에 추가됨
- 결과: w가 v보다 먼저 스택에 추가됨
- 역순: v가 w보다 앞

**직관적 설명**:
- 후위 순회는 "의존성이 있는 것을 먼저 처리"
- v→w에서 w가 먼저 스택에 들어감 (w는 v에 의존하지 않음)
- v는 w를 처리한 후 스택에 들어감
- 역순하면 v가 w보다 앞 (v를 먼저 처리)

**시각적 예시**:
```
DAG: A→B, A→C, B→D, C→D

DFS 시작 (A부터):
1. A 방문
2. B 방문 → D 방문 → D를 스택에 추가 → B를 스택에 추가
3. C 방문 → D는 이미 방문 → C를 스택에 추가
4. A를 스택에 추가

스택 (후위 순회): [D, B, C, A]
역순 (위상 정렬): [A, C, B, D] 또는 [A, B, C, D]
```

### 5.5 구현 코드

```python
def topologicalSort(g):
    def recur(v):
        visited[v] = True
        for w in g.adj[v]:
            if not visited[w]:
                recur(w)
        reverseList.append(v)  # 후위 순회

    visited = [False] * g.V
    reverseList = []

    for v in range(g.V):
        if not visited[v]:
            recur(v)

    reverseList.reverse()  # 역순
    return reverseList
```

**반복문 버전** (명시적 스택 사용):
```python
def topologicalSort_iterative(g):
    visited = [False] * g.V
    stack = []

    for v in range(g.V):
        if not visited[v]:
            temp_stack = [v]
            while temp_stack:
                curr = temp_stack[-1]
                if not visited[curr]:
                    visited[curr] = True
                    all_visited = True
                    for w in g.adj[curr]:
                        if not visited[w]:
                            temp_stack.append(w)
                            all_visited = False
                    if all_visited:
                        stack.append(temp_stack.pop())
                else:
                    temp_stack.pop()

    stack.reverse()
    return stack
```

### 5.6 시간 복잡도

**분석**:
- DFS 수행: O(V + E)
  - 각 정점을 한 번씩 방문: O(V)
  - 각 간선을 한 번씩 확인: O(E)
- 리스트 역순: O(V)
- **총 시간 복잡도**: O(V + E)

**공간 복잡도**: O(V)
- visited 배열: O(V)
- reverseList: O(V)
- 재귀 스택: O(V)

**최적성**:
- 모든 정점과 간선을 최소 한 번은 확인해야 하므로 O(V + E)는 최적

---

## 6. SCC (강한 연결 요소)

### 6.1 정의

**Strongly Connected Component (강한 연결 요소)**:
- 방향 그래프에서 서로 **양방향으로 도달 가능한** 정점들의 극대 부분집합
- SCC 내의 모든 정점 쌍 (v, w)에 대해:
  - v에서 w로 가는 경로 존재
  - w에서 v로 가는 경로 존재

**극대 (Maximal)**:
- SCC에 정점을 더 추가하면 강한 연결성이 깨짐
- 가능한 한 많은 정점을 포함

**예시**:
```
방향 그래프:
0→1, 1→2, 2→0, 2→3, 3→4, 4→5, 5→3

SCC:
- Component 0: {0, 1, 2} - 서로 사이클 형성
- Component 1: {3, 4, 5} - 서로 사이클 형성

0↔1↔2 (양방향 도달 가능)
3↔4↔5 (양방향 도달 가능)
하지만 0에서 3으로 가는 경로는 있지만 3에서 0으로는 없음
```

**Connected Component vs SCC**:

| 특성 | Connected Component | SCC |
|------|---------------------|-----|
| 그래프 타입 | 무방향 그래프 | 방향 그래프 |
| 연결 조건 | 경로 존재 | 양방향 경로 존재 |
| 극대성 | 동일 | 동일 |

### 6.2 Kosaraju-Sharir 알고리즘

**개요**:
- SCC를 찾는 효율적인 알고리즘
- Robert Kosaraju와 Micha Sharir가 독립적으로 발견
- 2번의 DFS로 구성

**알고리즘 단계**:

1. **역방향 그래프 생성**
   ```python
   gr = g.reverse()
   ```
   - 모든 간선의 방향을 반대로 뒤집음
   - v→w를 w→v로 변경

2. **역방향 그래프에서 위상 정렬**
   ```python
   order = topologicalSort(gr)
   ```
   - 역방향 그래프의 DFS 후위 순회 역순
   - 원본 그래프에서 "늦게 끝나는" 정점부터 처리하기 위함

3. **원본 그래프에서 위상 정렬 순서대로 DFS**
   ```python
   for v in order:
       if not visited[v]:
           DFS(g, v)
           count += 1
   ```
   - 각 DFS로 발견되는 정점들이 하나의 SCC

**완전한 구현**:
```python
class SCC:
    def __init__(self, g):
        # Step 1: 역방향 그래프 생성
        gr = g.reverse()

        # Step 2: 역방향 그래프의 위상 정렬
        order = topologicalSort(gr)

        # Step 3: 위상 정렬 순서대로 원본 그래프에서 DFS
        self.count = 0
        self.id = [-1] * g.V
        visited = [False] * g.V

        for v in order:
            if not visited[v]:
                self._dfs(g, v, visited)
                self.count += 1

    def _dfs(self, g, v, visited):
        visited[v] = True
        self.id[v] = self.count
        for w in g.adj[v]:
            if not visited[w]:
                self._dfs(g, w, visited)

    def connected(self, v, w):
        return self.id[v] == self.id[w]
```

### 6.3 왜 역방향 그래프의 위상 정렬 순서를 사용하는가?

**핵심 아이디어**:
- SCC들을 DAG로 축약(condensation)하면 위상 정렬 가능
- 역방향 그래프의 위상 정렬 = 원본 그래프 SCC DAG의 역위상 정렬

**단계별 설명**:

**1. SCC Condensation (축약)**:
- 각 SCC를 하나의 정점으로 축약
- SCC 간의 간선만 남김
- 결과는 항상 DAG (SCC 내부 사이클은 제거됨)

**예시**:
```
원본 그래프:
0→1→2→0 (SCC A)
2→3→4→5→3 (SCC B)

축약 그래프:
A → B (DAG)
```

**2. 역방향 그래프의 위상 정렬**:
```
역방향 그래프:
B → A (원본의 역)

위상 정렬: [B, A]
```

**3. 원본 그래프에서 이 순서로 DFS**:
```
B(3,4,5)부터 시작 → SCC B 발견
A(0,1,2)부터 시작 → SCC A 발견
```

**왜 이게 작동하는가?**

**증명 스케치**:

1. **SCC 간 간선 방향**:
   - 축약 그래프에서 SCC A → SCC B 간선이 있으면
   - 역방향 그래프에서는 SCC B → SCC A

2. **위상 정렬의 의미**:
   - 역방향 그래프의 위상 정렬: B가 A보다 앞
   - 원본 그래프에서는 A가 B보다 먼저 처리되어야 함 (역순)

3. **DFS 순서의 중요성**:
   - **sink SCC** (나가는 간선이 없는 SCC)부터 처리
   - sink SCC에서 DFS를 시작하면 다른 SCC로 벗어나지 않음
   - 역방향 그래프의 위상 정렬 순서 = 원본 그래프의 sink SCC부터 처리

**시각적 예시**:
```
원본 그래프:
A → B → C
(각각 SCC)

축약 그래프: A → B → C (DAG)

역방향 축약 그래프: C → B → A

역방향 그래프 위상 정렬: [C, B, A]

원본 그래프에서 C부터 DFS:
- C: SCC C 발견 (C에서 나가는 간선 없음)
- B: SCC B 발견 (B→C 있지만 C는 이미 방문)
- A: SCC A 발견 (A→B 있지만 B는 이미 방문)
```

**직관적 설명**:
- "의존성이 없는" SCC부터 처리
- 다른 SCC로 벗어나지 않도록 순서 보장
- 역방향 그래프의 위상 정렬이 이 순서를 제공

### 6.4 시간 복잡도

**단계별 분석**:

1. **역방향 그래프 생성**: O(V + E)
   - 모든 간선을 한 번씩 역방향으로 추가

2. **역방향 그래프 위상 정렬 (DFS)**: O(V + E)
   - 전체 그래프 DFS

3. **원본 그래프에서 DFS**: O(V + E)
   - 전체 그래프 DFS

**총 시간 복잡도**: O(V + E)
- 상수 배수를 무시하면 O(V + E)
- 각 단계가 O(V + E)이고 3단계이지만 Big-O에서는 O(V + E)

**공간 복잡도**: O(V + E)
- 역방향 그래프 저장: O(V + E)
- visited, id 배열: O(V)
- 재귀 스택: O(V)

**최적성**:
- 모든 정점과 간선을 확인해야 하므로 O(V + E)는 최적
- Tarjan 알고리즘도 O(V + E)이지만 1번의 DFS로 해결 (더 복잡)

### 6.5 응용 분야

1. **모듈 의존성 분석**:
   - 서로 순환 의존하는 모듈 그룹 찾기

2. **웹 페이지 그룹화**:
   - 상호 링크된 웹 페이지 클러스터

3. **소프트웨어 모듈 분석**:
   - 강하게 결합된 컴포넌트 식별

4. **게임 이론**:
   - 상태 공간에서 재귀적 게임 상태 찾기

---

## 7. 예상 시험 문제 유형

### 7.1 DFS/BFS 순회 결과 적기

**문제 유형**:
그래프가 주어졌을 때, 특정 시작 정점에서 DFS 또는 BFS를 수행한 결과를 적으시오.

**예제 1: DFS 순회**

```
그래프 (무방향):
    0 - 1 - 3
    |   |
    2   4

인접 리스트 (숫자 순서대로 정렬):
0: [1, 2]
1: [0, 3, 4]
2: [0]
3: [1]
4: [1]

문제: 정점 0에서 DFS를 시작할 때 방문 순서는?
```

**풀이**:
```
1. 0 방문
2. 0의 인접 정점: [1, 2]
   - 1 방문 (첫 번째)
3. 1의 인접 정점: [0, 3, 4]
   - 0은 이미 방문
   - 3 방문 (첫 번째 미방문)
4. 3의 인접 정점: [1]
   - 1은 이미 방문
   - 되돌아감
5. 1로 돌아와서 4 방문
6. 4의 인접 정점: [1]
   - 1은 이미 방문
7. 1로 돌아가고, 0으로 돌아가서 2 방문

방문 순서: 0 → 1 → 3 → 4 → 2
```

**예제 2: BFS 순회**

```
같은 그래프에서 BFS:

문제: 정점 0에서 BFS를 시작할 때 방문 순서는?
```

**풀이**:
```
큐: [0]
방문: []

1. 0 dequeue, 방문: [0]
   인접: [1, 2] → 큐: [1, 2]

2. 1 dequeue, 방문: [0, 1]
   인접: [0(방문), 3, 4] → 큐: [2, 3, 4]

3. 2 dequeue, 방문: [0, 1, 2]
   인접: [0(방문)] → 큐: [3, 4]

4. 3 dequeue, 방문: [0, 1, 2, 3]
   인접: [1(방문)] → 큐: [4]

5. 4 dequeue, 방문: [0, 1, 2, 3, 4]
   인접: [1(방문)] → 큐: []

방문 순서: 0 → 1 → 2 → 3 → 4
```

**차이점**:
- DFS: 0 → 1 → 3 → 4 → 2 (깊이 우선)
- BFS: 0 → 1 → 2 → 3 → 4 (레벨별)

**주의사항**:
- 인접 리스트의 순서가 중요 (문제에서 주어짐)
- 여러 답이 가능할 수 있음 (순서가 명시되지 않은 경우)

### 7.2 위상 정렬 결과 구하기

**문제 유형**:
DAG가 주어졌을 때 위상 정렬 결과를 구하시오.

**예제 1: 기본 위상 정렬**

```
DAG:
A → B → D
A → C → D
C → E

인접 리스트 (알파벳 순):
A: [B, C]
B: [D]
C: [D, E]
D: []
E: []

문제: 위상 정렬 결과를 구하시오.
```

**풀이 (DFS 후위 순회)**:
```
DFS 시작 (알파벳 순으로 시작):

1. A 방문
   - B 방문
     - D 방문
     - D 완료, 스택: [D]
   - B 완료, 스택: [D, B]
   - C 방문
     - D는 이미 방문
     - E 방문
     - E 완료, 스택: [D, B, E]
   - C 완료, 스택: [D, B, E, C]
   - A 완료, 스택: [D, B, E, C, A]

스택 (후위 순회): [D, B, E, C, A]
위상 정렬 (역순): [A, C, E, B, D]

검증:
- A → B: A가 B보다 앞 ✓
- A → C: A가 C보다 앞 ✓
- B → D: B가 D보다 앞 ✓
- C → D: C가 D보다 앞 ✓
- C → E: C가 E보다 앞 ✓
```

**다른 가능한 답**:
- [A, B, C, E, D]
- [A, C, B, E, D]

모두 유효 (간선 조건만 만족하면 됨)

**예제 2: 작업 스케줄링**

```
작업 의존성:
0(옷 입기) → 1(신발 신기) → 4(외출)
0 → 2(시계 차기)
3(양말 신기) → 1
3 → 5(모자 쓰기)
5 → 6(우산 들기)
6 → 4

인접 리스트 (숫자 순):
0: [1, 2]
1: [4]
2: []
3: [1, 5]
4: []
5: [6]
6: [4]

문제: 위상 정렬로 작업 순서를 정하시오.
```

**풀이**:
```
DFS 시작 (0부터):

0 → 1 → 4 완료 → 스택: [4]
1 완료 → 스택: [4, 1]
0 → 2 완료 → 스택: [4, 1, 2]
0 완료 → 스택: [4, 1, 2, 0]

3 → 1은 이미 방문
3 → 5 → 6 → 4는 이미 방문
6 완료 → 스택: [4, 1, 2, 0, 6]
5 완료 → 스택: [4, 1, 2, 0, 6, 5]
3 완료 → 스택: [4, 1, 2, 0, 6, 5, 3]

위상 정렬: [3, 5, 6, 0, 2, 1, 4]

의미: 양말 → 모자 → 우산 → 옷 → 시계 → 신발 → 외출
```

**주의사항**:
- 사이클이 있으면 위상 정렬 불가능
- 답이 여러 개일 수 있음

### 7.3 SCC 찾기

**문제 유형**:
방향 그래프가 주어졌을 때 강한 연결 요소(SCC)를 찾으시오.

**예제 1: 기본 SCC**

```
방향 그래프:
0 → 1
1 → 2
2 → 0
2 → 3
3 → 4
4 → 5
5 → 3

인접 리스트:
0: [1]
1: [2]
2: [0, 3]
3: [4]
4: [5]
5: [3]

문제: SCC를 모두 찾으시오.
```

**풀이 (Kosaraju-Sharir)**:

**Step 1: 역방향 그래프 생성**
```
역방향 인접 리스트:
0: [2]
1: [0]
2: [1]
3: [2, 5]
4: [3]
5: [4]
```

**Step 2: 역방향 그래프 위상 정렬**
```
DFS 후위 순회 (0부터 시작):
0 → 2 → 1 → 0 (사이클, 0은 이미 방문)
1 완료 → 스택: [1]
2 완료 → 스택: [1, 2]
0 완료 → 스택: [1, 2, 0]

3 → 2는 이미 방문
3 → 5 → 4 → 3 (사이클, 3은 이미 방문)
4 완료 → 스택: [1, 2, 0, 4]
5 완료 → 스택: [1, 2, 0, 4, 5]
3 완료 → 스택: [1, 2, 0, 4, 5, 3]

위상 정렬 (역순): [3, 5, 4, 0, 2, 1]
```

**Step 3: 원본 그래프에서 이 순서로 DFS**
```
순서: [3, 5, 4, 0, 2, 1]

1. 3부터 DFS:
   3 → 4 → 5 → 3 (사이클)
   SCC 1: {3, 4, 5}

2. 0부터 DFS (3,4,5는 이미 방문):
   0 → 1 → 2 → 0 (사이클)
   SCC 2: {0, 1, 2}

결과:
- SCC 1: {3, 4, 5}
- SCC 2: {0, 1, 2}
총 2개의 SCC
```

**예제 2: 복잡한 SCC**

```
방향 그래프:
0 → 1, 0 → 5
1 → 2, 1 → 3
2 → 0, 2 → 3
3 → 2, 3 → 5
4 → 2, 4 → 3
5 → 4
6 → 0, 6 → 4, 6 → 8, 6 → 9
7 → 6, 7 → 9
8 → 6
9 → 10, 9 → 11
10 → 12
11 → 4, 11 → 12
12 → 9

문제: SCC를 모두 찾으시오.
```

**풀이**:
```
SCC 분석:

1. {0, 1, 2, 3, 4, 5}
   - 0 → 1 → 2 → 0 (사이클)
   - 2 → 3 → 2 (사이클)
   - 3 → 5 → 4 → 2 → 3 (사이클)
   - 모두 서로 도달 가능

2. {6, 8}
   - 6 → 8 → 6 (사이클)

3. {7}
   - 혼자 (나가는 간선만 있음)

4. {9, 10, 11, 12}
   - 9 → 10 → 12 → 9 (사이클)
   - 9 → 11 → 12 → 9 (사이클)
   - 모두 서로 도달 가능

총 5개의 SCC
```

**시험 팁**:

1. **작은 사이클 찾기**:
   - 양방향 경로가 있는 정점 쌍 찾기
   - A → B → C → A 형태

2. **SCC 병합**:
   - 작은 SCC들이 더 큰 SCC로 합쳐질 수 있음
   - 모든 정점 쌍 간 양방향 경로 확인

3. **검증**:
   - SCC 내 모든 정점 쌍이 양방향 도달 가능한지 확인
   - 서로 다른 SCC 간에는 최대 한 방향 경로만 있어야 함

4. **축약 그래프**:
   - 각 SCC를 하나의 노드로 표현
   - 결과는 항상 DAG

**손으로 풀 때 팁**:
- 작은 사이클부터 찾기
- 양방향 간선 표시
- 연결된 사이클들 병합
- 최종적으로 각 SCC 번호 부여

---

## 추가 참고사항

### 그래프 알고리즘 비교표

| 알고리즘 | 그래프 타입 | 시간 복잡도 | 공간 복잡도 | 자료구조 | 용도 |
|---------|-----------|-----------|-----------|---------|------|
| DFS | 무방향/방향 | O(V+E) | O(V) | 스택(재귀) | 경로 찾기, 위상 정렬, SCC |
| BFS | 무방향/방향 | O(V+E) | O(V) | 큐 | 최단 경로, 레벨별 탐색 |
| CC | 무방향 | O(V+E) | O(V) | DFS | 연결 요소 찾기 |
| Topological Sort | DAG | O(V+E) | O(V) | DFS | 작업 순서, 의존성 해결 |
| SCC | 방향 | O(V+E) | O(V+E) | DFS×2 | 강한 연결 요소 찾기 |

### 핵심 개념 정리

1. **그래프 표현**:
   - 인접 리스트가 대부분 효율적 (O(V+E) 공간)
   - 인접 행렬은 밀집 그래프나 간선 확인이 빈번할 때

2. **DFS vs BFS**:
   - DFS: 깊이 우선, 재귀, 후위 순회 가능
   - BFS: 너비 우선, 큐, 최단 경로 보장

3. **전처리의 힘**:
   - CC: O(V+E) 전처리로 O(1) 쿼리
   - SCC: O(V+E)로 모든 강한 연결 요소 찾기

4. **위상 정렬**:
   - DAG 필수
   - DFS 후위 순회 역순
   - 작업 스케줄링의 핵심

5. **SCC**:
   - 양방향 도달 가능성
   - Kosaraju-Sharir: 역방향 그래프 + 위상 정렬
   - 모듈 의존성 분석에 중요

### 시험 준비 체크리스트

- [ ] 그래프 기본 용어 암기 (정점, 간선, 차수, 경로, 사이클)
- [ ] 인접 리스트 vs 인접 행렬 차이와 장단점
- [ ] DFS 동작 원리 및 손코딩 가능
- [ ] BFS 동작 원리 및 손코딩 가능
- [ ] DFS/BFS 손으로 순회 결과 적기 연습
- [ ] 위상 정렬 알고리즘 이해 및 손으로 계산 가능
- [ ] SCC 정의 및 Kosaraju-Sharir 알고리즘 단계 이해
- [ ] 각 알고리즘의 시간/공간 복잡도 암기

---

**시험 성공을 기원합니다!**

---

## 기출 퀴즈 문제 (PDF 원본)

---

### Q1. 그래프 생성 코드 (1/1점)

**문제**: 아래 그림과 같은 그래프를 생성하는 코드로 올바른 것은?

```
그래프 모양:
    0
   / \
  1---2
(정점 0, 1, 2가 삼각형으로 연결)
```

**선택지**:
```python
# 선택지 1 (오답)
g = Graph(2)
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(1, 2)

# 선택지 2 (정답) ✅
g = Graph(3)
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(1, 2)
```

**정답**: `Graph(3)` 사용

**해설**: 생성자 함수의 인자는 **정점의 수**를 나타냄. 정점이 0, 1, 2 세 개이므로 `Graph(3)`.

---

### Q2. 그래프 저장 방식 (1/1점)

**문제**: 그래프를 저장하는 방식 중 정점 v에 인접한 모든 정점의 목록을 얻기에 가장 효율적인 방식은?

**선택지**:
- 간선의 집합으로 표현하는 방식
- Adjacency-matrix 방식
- **Adjacency-list 방식** ✅

**정답**: Adjacency-list 방식

**해설**: Adjacency-list 방식은 **상수 시간** O(1)에 인접 정점 목록 접근 가능. (목록 자체 순회는 O(degree(v)))

---

### Q3. DFS 방문 순서 ⭐️ (1/1점)

**문제**: 아래와 같이 adjacency-list 방식으로 저장된 그래프에 대해 정점 0을 시작점으로 DFS를 수행했다. 정점을 방문하는 순서로 올바른 것은?

```
그래프 모양:
    0
    |
    1
   /|\
  3 | 5
    |/|
    2 |
    |/
    4

adj[] 리스트:
0 → [1]
1 → [0, 5, 3, 2]  ⬅️ 이 순서가 중요!
2 → [1, 4]
3 → [1]
4 → [2, 5]
5 → [1, 4]
```

**선택지**:
- **0, 1, 5, 4, 2, 3** ✅
- 0, 1, 3, 5, 4, 2
- 0, 1, 3, 2, 4, 5
- 0, 1, 2, 4, 5, 3

**정답**: 0, 1, 5, 4, 2, 3

**해설**:
- 정점 1에서 adj[1] 목록을 보면 **[0, 5, 3, 2]** 순서
- 0은 이미 방문했으므로 다음 차례인 **5를 먼저 방문**
- **핵심**: adj[] 리스트에 저장된 순서대로 방문 시도!

**DFS 과정 추적**:
```
0 방문 → adj[0]=[1] → 1 방문
1 방문 → adj[1]=[0,5,3,2] → 0 방문됨, 5 방문
5 방문 → adj[5]=[1,4] → 1 방문됨, 4 방문
4 방문 → adj[4]=[2,5] → 2 방문
2 방문 → adj[2]=[1,4] → 모두 방문됨, 백트랙
백트랙 → 1로 돌아가서 3 방문
3 방문 → adj[3]=[1] → 방문됨, 완료

결과: 0 → 1 → 5 → 4 → 2 → 3
```

---

### Q4. BFS 경로 찾기 ⭐️ (1/1점)

**문제**: 아래와 같이 adjacency-list 방식으로 저장된 그래프에 대해 정점 0을 시작점으로 BFS를 수행했다. BFS가 찾는 4까지의 경로는 무엇인가?

```
(Q3과 동일한 그래프)

adj[] 리스트:
0 → [1]
1 → [0, 5, 3, 2]  ⬅️ 이 순서가 중요!
2 → [1, 4]
3 → [1]
4 → [2, 5]
5 → [1, 4]
```

**선택지**:
- 0 → 1 → 2 → 4
- **0 → 1 → 5 → 4** ✅

**정답**: 0 → 1 → 5 → 4

**해설**:
- 정점 1에서 adj[1] 목록을 보면 **[0, 5, 3, 2]** 순서
- 아직 방문하지 않은 5, 3, 2 중 **5를 먼저 방문**하게 됨
- 따라서 5로부터 4를 방문
- 이후에 정점 2에서는 4를 이미 방문한 것으로 보고 더는 방문하지 않음

**BFS 과정 추적**:
```
큐: [0], 방문: {0}
→ 0 dequeue, 1 enqueue
큐: [1], 방문: {0,1}
→ 1 dequeue, 5,3,2 enqueue (0은 이미 방문)
큐: [5,3,2], 방문: {0,1,5,3,2}
→ 5 dequeue, 4 enqueue (1은 이미 방문)
큐: [3,2,4], 방문: {0,1,5,3,2,4}

4를 발견한 경로: 0 → 1 → 5 → 4
```

---

### Q5. Connected Component 성질 (1/1점)

**문제**: Connected component에 대한 설명으로 올바른 것은?

**선택지**:
- connected(v, v) == True이다. (반사적)
- connected(a, b) == True이고 connected(b, c) == True라면, connected(a, c)도 True이다. (추이적)
- connected(v, w) == True라면, connected(w, v)도 True이다. (대칭적)
- **세 문장 모두 올바르다.** ✅

**정답**: 세 문장 모두 올바르다.

**해설**: Connected Component의 connected 관계는 **동치 관계(Equivalence Relation)**의 세 가지 성질을 모두 만족:
1. **반사적 (Reflexive)**: 모든 정점은 자기 자신과 연결됨
2. **대칭적 (Symmetric)**: v와 w가 연결되면 w와 v도 연결됨
3. **추이적 (Transitive)**: a-b 연결, b-c 연결이면 a-c도 연결됨

---

## 퀴즈 핵심 요약

| 문제 | 핵심 포인트 |
|------|-----------|
| Q1 | Graph(V) 생성자의 인자 = **정점의 개수** |
| Q2 | Adjacency-list가 인접 정점 접근에 가장 효율적 |
| Q3 | DFS는 **adj[] 리스트 순서**대로 방문 |
| Q4 | BFS도 **adj[] 리스트 순서** 영향 받음 |
| Q5 | Connected 관계는 **동치 관계** (반사, 대칭, 추이) |


---

## 📝 퀴즈 문제

# Week 9 - Graph 퀴즈 정리

## Part 1 (p.1-30): Digraph 표현 및 탐색 기초

### Q1. Digraph 개수 (p.16)
**V개 정점 가진 서로 다른 digraph 개수는?**

> 조건:
> - 자기 자신으로의 간선 v → v도 가능
> - 같은 방향의 v → w 간선은 최대 1개
> - 단, 다른 방향의 간선은 별개 (1 → 2와 1 ← 2 동시 존재 가능)

| 보기 | 정답 |
|------|------|
| V | |
| 2^V | |
| 2^(V²) | ✓ |
| 2^(2^V) | |

**해설**: V개 정점에서 가능한 간선의 총 개수는 V² (자기 자신 포함). 각 간선이 있거나 없으므로 2^(V²)

---

### Q2. Adjacency-list에서 나가는 간선 탐색 시간 (p.16)
**Digraph를 adjacency-list 방식으로 표현했다. 정점 v로부터 나가는 모든 간선을 탐색하려면 보기 중 무엇에 비례한 시간이 걸리나?**

| 보기 | 정답 |
|------|------|
| indegree(v) | |
| outdegree(v) | ✓ |
| V | |
| V + E | |

**해설**: adj[v]에는 v에서 나가는 정점만 저장되어 있으므로, 나가는 간선 수(outdegree)에 비례

---

### Q3. Adjacency-list에서 들어오는 간선 탐색 시간 (p.16)
**Digraph를 adjacency-list 방식으로 표현했다. 정점 v로 들어오는 모든 간선을 탐색하려면 보기 중 무엇에 비례한 시간이 걸리나?**

> (각 정점 v의 인접 목록 adj[v]에는 v에서 나가는 간선만 저장했다고 가정)

| 보기 | 정답 |
|------|------|
| indegree(v) | |
| outdegree(v) | |
| V | |
| V + E | ✓ |

**해설**: 들어오는 간선은 별도로 저장되지 않으므로, 모든 정점의 인접 목록을 확인해야 함. 따라서 V + E에 비례

---

### Q4. Digraph 탐색 시간 (p.17)
**Adjacency-list 형식으로 저장한 Digraph를 탐색하는 시간이 V + E인 이유는?**

**해설**:
- 각 정점을 한 번씩 방문 → V
- 각 간선을 한 번씩 확인 → E
- 총 V + E

---

### Q5. DFS 탐색 순서 (p.25)
**그래프의 정점 0에서 DFS를 시작하면 어떤 경로를 어떤 순서로 찾게 되나?**

```
adj[0] = [1,5]
adj[1] = []
adj[2] = [0,3]
adj[3] = [2,5]
adj[4] = [2,3]
adj[5] = [4]
...
```

> 조건: 아직 방문하지 않은 인접한 정점을 깊이 우선으로 방문

**풀이**: 0 → 1 → (backtrack) → 5 → 4 → 2 → 3 → ...

---

### Q6. BFS 탐색 순서 (p.26)
**그래프의 정점 0에서 BFS를 시작하면 어떤 경로를 어떤 순서로 찾게 되나?**

**풀이**: 0 → 1, 5 → 4 → 2, 3 → ...

---

### Q7. DFS vs BFS 경로 비교 (p.26)
**정점 0에서 3까지의 경로를 DFS에서 찾은 경로와 비교해 보자. 어느 쪽이 최소 간선수 경로인가?**

**정답**: BFS가 최소 간선수 경로를 찾음 (BFS는 출발지로부터의 거리 순으로 탐색하므로)

---

### Q8. Multi-source BFS (p.28)
**{0, 6}을 multi-source로 해서 msBFS를 수행했을 때 정점을 방문하는 순서와 찾는 경로를 그려보시오.**

> 조건: 정점 v에서 인접한 정점이 여럿이라면, 번호가 증가하는 순서로 방문

**결과**:
- s = {0, 6}
- 5까지 최단 경로: 0→5
- 4까지 최단 경로: 6→4
- 9까지 최단 경로: 6→9

---

## 핵심 개념 정리

### Undirected vs Directed Graph
| 구분 | Undirected Graph | Directed Graph (Digraph) |
|------|------------------|--------------------------|
| 간선 | 방향성 없음 | 방향성 있음 |
| 차수 | degree(v) | indegree(v), outdegree(v) |
| 연결성 | connected | strongly-connected |
| 저장 | 양방향 모두 저장 | 나가는 방향만 저장 |

### 탐색 알고리즘
| 알고리즘 | 특징 | 자료구조 |
|----------|------|----------|
| DFS | 깊이 우선 탐색 | Stack (재귀) |
| BFS | 너비 우선 탐색, 최소 간선수 경로 | Queue |
| msBFS | 여러 출발점에서 BFS | Queue (초기에 여러 정점 삽입) |

---

## Part 2 (p.31-60): Digraph 탐색 활용 및 Topological Sort

### Q9. Multi-source BFS 실습 (p.31)
**다음 그래프에 대해 출발지 s={4, 7}로부터 multi-source BFS를 수행했을 때, 각 목적지에 대해 발견하는 경로를 발견하는 순서대로 써보시오.**

> ※ 여러 정점에 인접할 때는 번호가 작은 정점을 먼저 queue에 넣는다고 가정

| 목적지 | BFS가 발견한 최소 간선 경로 |
|--------|------------------------|
| 4 | 4 |
| 7 | 7 |
| 2 | 4→2 |
| 3 | 4→3 |
| 6 | 7→6 |
| 9 | 7→9 |

**핵심**: s={4, 7} 모두에서 도달 가능한 곳이라면, 더 가까운 쪽이 먼저 찾음

---

### Q10. msBFS 결과 분석 (p.31)
**탐색 결과를 보면 어떤 정점이 4에 더 가깝고, 어떤 정점은 7에 더 가까운지를 알 수 있는가?**

**정답**: 예, 경로의 시작점을 보면 알 수 있음 (4→로 시작하면 4에 더 가깝고, 7→로 시작하면 7에 더 가까움)

---

### Q11. Multi-source DFS (p.32)
**multi-source BFS가 있다면, multi-source DFS는 없는가?**

**정답**: msDFS의 의미가 없음
- BFS(0) → BFS(6) ≠ msBFS(0, 6) (다른 결과)
- DFS(0) → DFS(6) = msDFS(0, 6) (같은 결과)
- DFS는 '병렬' 탐색하는 방법이 아니기 때문

---

### Q12-15. Topological Order 검증 (p.52-53)

**Q12.** 세 가지 순서(0,1,3,2 / 0,3,1,2 / 3,0,1,2) 모두 0→1→2와 3→2 순서 만족함을 확인하시오.

**Q13.** 두 가지 순서(3,6,0,5,2,1,4 / 3,6,0,5,1,4,2) 모두 topological order 정의 만족함 확인하시오.

**Q14.** 1과 4의 순서는 바꾸어도 되나?
- **정답**: 예, 1과 4 사이에 경로가 없으므로 순서 바꿔도 됨

**Q15.** 2와 4의 순서는 바꾸어도 되나?
- **정답**: 아니오, 2→4 경로가 있으므로 2가 4보다 먼저 와야 함

---

## 핵심 개념 정리 (Part 2)

### Digraph 탐색 활용
| 활용 분야 | 탐색 방법 | 설명 |
|-----------|----------|------|
| Control-flow 분석 | DFS/BFS | Unreachable code, 무한 loop 탐지 |
| Garbage Collection | DFS/BFS | Root에서 도달 불가능한 객체 삭제 |
| Web Crawling | msBFS 선호 | 다양한 도메인 병렬 탐색 |
| Topological Sort | DFS | 선후관계에 맞는 순서 찾기 |

### Topological Sort
- **정의**: v → w 경로 있다면 v 후에 w 오도록 하는 순서
- **조건**: Cycle 없는 digraph에서만 유효한 topological order 존재
- **방법**: DFS 수행 후, 반환 순서의 역순으로 기록
- **특징**: 같은 그래프에 여러 topological order 존재 가능

### BFS vs DFS for Topological Sort
| 구분 | DFS | BFS |
|------|-----|-----|
| 적합성 | 변형 없이 사용 가능 | 변형 필요 (Kahn's algorithm) |
| 원리 | 물이 가득 차는 역순 | indegree=0인 정점부터 처리 |
| Cycle 그래프 | 적용 가능 | 적용 불가 |

---

## Part 3 (p.61-90): Topological Sort 구현 및 SCC

### Q16. DFS로 Topological Order 역순을 얻는 이유 (p.63)
**v → … → m → … → w 와 같은 선후관계가 있을 때, DFS를 w, m, v 중 어느 점에서 시작해도 w가 v보다 먼저 목록에 기록되는 이유는?**

**해설**:
- DFS는 본질적으로 topological order를 잘 지키며 탐색하는 방법
- v → w 경로가 있으면, DFS 특성상 w가 먼저 "더는 방문할 곳 없음" 상태가 됨
- 따라서 아무런 변형 없이 DFS 수행해도 topological order 정확히 찾음

---

### Q17. Topological Order 실습 (p.65)
**번호의 오름 차순으로 정점을 방문한다고 가정하고 topological order를 얻어 보시오.**

```
그래프 구조:
0 → 1
0 → 2
0 → 5
1 → 4
3 → 2
3 → 4
3 → 5
3 → 6
5 → 2
6 → 0
6 → 4
```

**풀이**: DFS(0), DFS(1), ... 순서로 수행하며 result 리스트 구성

---

### Q18. Topological Sort 수행 시간 (p.69)
**Topological Sort의 수행 시간은 다음 중 무엇에 비례하나?**

| 보기 | 정답 |
|------|------|
| V | |
| E | |
| V + E | ✓ |
| V × (V + E) | |

**해설**: DFS 한 번 수행하므로 V + E에 비례

---

### Q19. SCC 개념 이해 (p.72)
**아래 그래프에서 같은 SCC(Strongly-Connected Component)에 속하는 정점끼리 묶어 보시오.**

> **SCC 정의**:
> - strongly-connected(v, w): v→w, w→v 경로 모두 존재
> - SCC: 서로 간에 모두 strongly-connected인 정점의 최대 집합

| 그래프 | SCC |
|--------|-----|
| G1 (0→1↔2) | {0}, {1, 2} |
| G2 (0→1→2→4→5, 3→4→5) | {0}, {1, 2}, {3}, {4, 5} |
| G3 (사이클 포함) | 내부 사이클 기준 그룹화 |
| G4 (0→1↔2) | {0}, {1, 2} |

---

### Q20. SCC 특성 확인 (p.73)
**SCC는 다음 특성을 만족함을 확인하시오.**

**(1)** 같은 SCC 내부에는 반드시 **cycle** 존재 (즉 양방향 경로 존재)

**(2)** 서로 다른 SCC 간에는:
- 간선이 없거나
- 간선이 **한 방향으로만** 존재
- 즉, 서로 다른 SCC 간에는 **cycle 없음**

---

### Q21. Cycle 없는 Digraph의 SCC 개수 (p.74)
**Cycle 없는 digraph에는 몇 개의 SCC가 있나?**

| 보기 | 정답 |
|------|------|
| 0 | |
| 1 | |
| V | ✓ |
| E | |

**해설**: Cycle이 없으면 각 정점이 독립적인 SCC (자기 자신만 포함)

---

### Q22. 복잡한 그래프 SCC 찾기 (p.75)
**다음 그래프에서 같은 SCC에 속하는 정점끼리 묶어 보시오. (Hint: 5개의 SCC)**

```
13개 정점 그래프 (0~12)
```

**정답** (5개 SCC):
- SCC a: {0, 1, 2, 3, 4, 5}
- SCC b: {6, 8}
- SCC c: {7}
- SCC d: {9, 10, 11, 12}
- SCC e: (나머지)

---

### Q23. Brute-force SCC 탐지 성능 (p.77)
**Naïve한 (Brute-force) 방법: 모든 정점의 쌍 v, w에 대해 DFS(v)와 DFS(w) 수행해 양방향 도달 확인. 이 방법의 성능은 무엇에 비례하나?**

**정답**: V² × (V + E)
- 모든 쌍: V²
- 각 쌍에 대해 DFS 2번: V + E

---

### Q24. SCC 분리를 위한 DFS 순서 (p.80-81)
**서로 다른 SCC 간 간선이 있다면, 어떤 순서로 DFS를 수행해야 서로 다른 SCC를 분리해서 찾을 수 있을까?**

**정답**: SCC를 한 정점으로 본 그래프에서 **topological order의 역순**으로 DFS 수행

---

### Q25. Reverse Graph를 이용한 SCC 찾기 (p.85-86)
**그래프 G의 reverse graph G^R의 topological order를 찾고, 그 순서로 G에 DFS를 수행해 SCC를 찾으시오.**

**방법**:
1. G^R에서 DFS로 topological order 얻기
2. 그 순서로 G에 DFS 수행하며 방문한 정점을 같은 SCC로 기록

---

### Q26. Kosaraju-Sharir 알고리즘 시간 복잡도 (p.89)
**Kosaraju-Sharir 알고리즘이 digraph에서 SCC를 찾는 시간은 다음 중 무엇에 비례하나?**

| 보기 | 정답 |
|------|------|
| V | |
| E | |
| V + E | ✓ |
| V × (V + E) | |

**해설**: Phase 1 (DFS로 topological order) + Phase 2 (DFS로 SCC 찾기) = 2 × (V + E) = O(V + E)

---

### Q27. SCC 찾는 잘못된 방법 (p.90)
**다음 중 digraph에서 SCC를 찾는 방법으로 잘못된 것은?**

| 방법 | 정답 |
|------|------|
| (Phase 1) DFS로 G^R의 topological order 얻고 → (Phase 2) 그 순서로 G에 DFS 수행 | ○ |
| (Phase 1) DFS로 G^R의 topological order 얻고 → (Phase 2) 그 순서로 G에 BFS 수행 | ○ |
| (Phase 1) BFS로 G^R의 topological order 얻고 → (Phase 2) 그 순서로 G에 DFS 수행 | ✗ |

**해설**: BFS로는 topological order를 얻을 수 없음 (변형 필요)

---

## 핵심 개념 정리 (Part 3)

### Strongly-Connected Component (SCC)
| 개념 | 설명 |
|------|------|
| strongly-connected(v, w) | v→w, w→v 경로 모두 존재 |
| SCC | 서로 간에 모두 strongly-connected인 정점의 최대 집합 |
| SCC 내부 특성 | 반드시 cycle 존재 |
| SCC 간 특성 | cycle 없음 (단방향 또는 간선 없음) |

### Kosaraju-Sharir 알고리즘
| 단계 | 내용 |
|------|------|
| Phase 1 | Reverse graph G^R에 DFS 적용해 topological order 얻기 |
| Phase 2 | 그 순서로 원래 그래프 G에 DFS (or BFS) 수행해 SCC 찾기 |
| 시간 복잡도 | O(V + E) |

### SCC 활용 분야
- 생태계에서 먹이 사슬 관계 분석
- SW 모듈 간 dependency 관계 파악
- 패키지 관리 및 최적화

---

## Part 4 (p.91-110): FAQ 및 실습

### Q28. FAQ1 - SCC 내부 cycle과 Topological Sort (p.91)
**서로 다른 SCC 간에는 cycle 없지만, 각 SCC 내부에는 cycle 있다. 그래도 topological sort 사용해도 괜찮은가?**

**정답**: Yes
- 방문했던 곳은 다시 방문하지 않는다는 규칙만 지키면 문제 없음
- 같은 component 내 정점 간 순서는 상관 없음
- 서로 다른 component의 정점 간 순서만 topological order에 맞게 나오면 됨

---

### Q29. FAQ2 - Topological Order에서 Component 정점 순서 (p.92)
**Reverse graph의 topological order에서 component b에 속하는 5가 마지막에 온 이유는? Phase 2에서 원하는 순서로 DFS를 수행하지 못하게 되는 경우가 발생하지 않는가?**

**정답**: 문제 없음
- Topological order에서 **각 component에 대해 가장 먼저 나오는 정점**만 보면 component-level에서 원하는 순서와 같음
- 같은 component 내 다른 정점들의 순서는 상관 없음 (어차피 같은 SCC로 묶임)

---

### Q30. FAQ3 - G^R 대신 G의 Topological Order 역순 사용 (p.93)
**Phase 1에서 reverse graph의 topological order 얻는 대신 원래 graph의 topological order 얻은 후 뒤집으면 되지 않을까?**

**정답**: 안 됨
- 하위 component의 모든 정점보다 상위 component의 일부 정점이 먼저 기록되는 경우 발생
- 예: 9, 10, 11, 12보다 8이 먼저 기록됨
- G의 topological order 역순 ≠ G^R의 topological order

---

### Q31. Kosaraju-Sharir 알고리즘 실습 1 (p.94)
**다음 digraph에 Kosaraju-Sharir 알고리즘 적용해 SCC를 찾으시오.**

```
정점: 0, 1, 2, 3, 4, 5
간선: 0→1, 1→2, 2→4, 3→5, 4→0, 4→1, 5→3, 5→4
```

**풀이 단계**:
1. G^R의 topological order 구하기
2. 그 순서로 G에 DFS 수행해 SCC 찾기

**정답**: {0, 1, 2, 4}, {3, 5}

---

### Q32. Kosaraju-Sharir 알고리즘 실습 2 (p.95)
**다음 digraph에 Kosaraju-Sharir 알고리즘 적용해 SCC를 찾으시오.**

```
정점: 0, 1, 2, 3, 4, 5, 6
간선: 0→1, 1→2, 1→3, 2→3, 2→4, 3→4, 5→6, 6→2, 6→5
```

**정답**: {0}, {1}, {2}, {3}, {4}, {5, 6}

---

## 핵심 개념 정리 (Part 4)

### Digraph 기본 탐색 알고리즘 비교 (p.107)
| 알고리즘 | 방법 | 특성 |
|----------|------|------|
| **DFS** | 출발지 s에서 최대한 깊이까지 가본 후 돌아 나옴 | 도달 가능한 곳 모두 찾음, 임의 경로, **Topological order 항상 지킴**, O(V+E) |
| **BFS** | 출발지 s에서 같은 거리에 갈 수 있는 곳을 병렬로 탐색 | 도달 가능한 곳 모두 찾음, **최소 간선 경로**, Topological order 어기는 경우 있음, O(V+E) |
| **Multi-source BFS** | 둘 이상의 출발지에서 같은 거리 모든 곳 병렬 탐색 | 동시 출발지로 더 다양한 목적지 탐색 가능, O(V+E) |

### Digraph 탐색 알고리즘 활용 어플리케이션 (p.108)
| 어플리케이션 | 활용 알고리즘 | 설명 |
|-------------|--------------|------|
| 프로그램 흐름 분석 | DFS or BFS | 도달 불가능 코드, 무한 루프 탐지 |
| Garbage Collection | DFS or BFS | 참조되지 않은 객체 확인 및 삭제 |
| Web Crawling | BFS or msBFS | Root 사이트에서 링크 따라 사이트 수집 |
| Topological Sort | DFS | 선후관계에 맞는 순서대로 정렬 |
| SCC 탐지 | DFS → (DFS or BFS) | Kosaraju-Sharir 알고리즘 |

### SCC 클래스 구현 요약 (p.99, 103)
```python
class SCC:
    def __init__(self, g):
        # (1) g의 reverse 그래프에 대한 topological order 얻기
        # (2) 그 순서로 DFS/BFS 수행하며 같은 component로 표시
        # self.id[v]: v가 속한 component id (0부터 시작)
        # self.count: component의 수

    def connected(self, v, w):
        # self.id[v] == self.id[w] 이면 True
        # 수행 시간: O(1) (상수 시간)
```

---

## 전체 퀴즈 요약

| Part | 페이지 | 주요 내용 | 퀴즈 수 |
|------|--------|----------|---------|
| Part 1 | p.1-30 | Digraph 표현, DFS/BFS 기초 | Q1-Q8 |
| Part 2 | p.31-60 | msBFS, Topological Sort 기초 | Q9-Q15 |
| Part 3 | p.61-90 | Topological Sort 구현, SCC | Q16-Q27 |
| Part 4 | p.91-110 | FAQ, 실습, 알고리즘 정리 | Q28-Q32 |
| **총계** | | | **32문제** |

