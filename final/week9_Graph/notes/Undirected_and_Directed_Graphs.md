# Undirected and Directed Graphs

> Graph의 표현 방법, 탐색 방법 및 이들의 활용도에 대해 이해

## 목차

1. 예습자료&퀴즈 주요내용 복습 + 공지사항
2. Digraph(Directed Graph)의 표현(저장) 방법
3. Digraph에 대한 탐색 (DFS, BFS, msBFS)
4. Digraph 탐색의 활용 예: 프로그램 흐름 분석, Garbage Collection, 웹 크롤링
5. Digraph 탐색의 활용 예: Topological Sort
6. Digraph 탐색의 활용 예: Strongly-Connected Component의 탐지
7. 실습: Kosaraju-Sharir 알고리즘 구현

---

## 1. Undirected Graph vs Digraph (Directed Graph)

### 기본 개념

| Undirected Graph | Digraph (Directed Graph) |
|------------------|--------------------------|
| 간선에 방향성 **없는** 그래프 | 간선에 방향성 **있는** 그래프 |
| 대부분의 도로가 양방향 통행 가능한 경우 | 일방통행인 도로도 존재하는 경우 |
| 인터넷 통신: 대부분 양방향 통신 | 방향성이 있는 관계 |

- Undirected Graph는 "모든 간선이 양방향으로 있는" Digraph로 볼 수 있음
- 따라서 Digraph의 **부분집합**
- Undirected graph 알고리즘: 조건에 맞는 일부 경우에만 동작하므로 상대적으로 **간단**
- Digraph 알고리즘: 더 다양한 경우에 대해 모두 동작해야 하므로 상대적으로 더 **복잡**

### 용어 정의

#### Undirected Graph

| 용어 | 정의 |
|----|-----|
| 정점 | 그래프 구성하는 점 |
| V | 정점 수 |
| 간선, 절선 | 정점을 연결하는 선(방향 없음) |
| E | 간선 수 |
| degree(v), 차수 | v에 연결된 간선 수 |
| v-w path | v에서 w까지 연결하는 경로 |
| cycle | 시작점 = 끝점인 경로 |
| length of path | 경로 따라 거쳐가는 간선 수 |
| connected(v,w) | v와 w 연결하는 경로 존재 |
| connected component | 서로 간 모두 연결된 정점의 최대 집합 |

#### Digraph (Directed Graph)

| 용어 | 정의 |
|----|-----|
| 정점 | 그래프 구성하는 점 |
| V | 정점 (Vertex) 수 |
| 간선, 절선 | 정점을 연결하는 선(방향 있음) |
| E | 간선 (Edge) 수 |
| indegree(v) | v로 들어오는 간선 수 |
| outdegree(v) | v에서 나가는 간선 수 |
| v→w path | v에서 w까지 (방향에 따라) 연결하는 경로 |
| cycle | 시작점 = 끝점인 경로 |
| length of path | 경로 따라 거쳐가는 간선 수 |
| strongly-connected(v,w) | v에서 w까지 경로 존재 AND w에서 v까지 경로 존재 |
| strongly-connected component | 서로 간 모두 연결된 정점의 최대 집합 |

---

## 2. Digraph의 표현(저장) 방식

### Adjacency-list (인접 목록)

각 점에서 **나가는 정점**의 목록 저장

```
adj[]
0  →  [1,5]
1  →  []
2  →  [0,3]
3  →  [2,5]
4  →  [2,3]
5  →  [4]
...
```

- 각 간선은 **한 번씩만** 목록에 저장됨
- 그래프 탐색 중 정점 v에 도달했을 때, 다음 방문할 정점의 목록을 **상수 시간**에 얻어올 수 있음

### 왜 adjacency-list 방식을 사용하나?

| 방식 | 인접 정점 탐색 시간 |
|----|-------------|
| Adjacency-list | **상수 시간** (outdegree(v)) |
| Edge-list | E(간선 수)에 비례 |
| Adjacency-matrix | V(정점 수)에 비례 |

1. 각 정점에 인접한 정점을 iterate하는 기능 많이 필요
2. 많은 실제 문제의 경우 그래프의 정점은 매우 많으나 sparse하므로

### 코드 구현

#### Undirected Graph

```python
class Graph:
    def __init__(self, V):
        self.V = V
        self.E = 0
        self.adj = [[] for _ in range(V)]

    def addEdge(self, v, w):
        self.adj[v].append(w)
        self.adj[w].append(v)  # 양방향
        self.E += 1

    def degree(self, v):
        return len(self.adj[v])
```

#### Digraph (Directed Graph)

```python
class Digraph:
    def __init__(self, V):
        self.V = V
        self.E = 0
        self.adj = [[] for _ in range(V)]

    def addEdge(self, v, w):
        self.adj[v].append(w)  # v→w 방향 간선만
        self.E += 1

    def outDegree(self, v):
        return len(self.adj[v])

    def reverse(self):
        """모든 간선을 반대 방향으로 뒤집은 그래프 (G^R) 생성"""
        g = Digraph(self.V)
        for v in range(self.V):
            for w in self.adj[v]:
                g.addEdge(w, v)  # G에 v→w 있으면 G^R에는 w→v
        return g
```

### Reverse Graph 활용 예

출발지 s → 다른 모든 정점까지 경로를 찾는 알고리즘이 있을 때,
**도착지 t까지의 모든 경로**를 찾으려면?

→ G^R에서 t를 출발점으로 해서 같은 알고리즘 수행

### 복잡도 관련 퀴즈

- **V개 정점 가진 서로 다른 digraph 개수**: 2^(V²)
- **정점 v로부터 나가는 모든 간선 탐색 시간**: outdegree(v)
- **정점 v로 들어오는 모든 간선 탐색 시간**: V + E (나가는 간선만 저장했으므로)
- **Adjacency-list 형식 Digraph 탐색 시간**: V + E

---

## 3. Digraph에 대한 탐색 (DFS, BFS, msBFS)

### DFS (Depth-First Search)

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
        self.visited = [False for _ in range(g.V)]
        self.fromVertex = [None for _ in range(g.V)]
        recur(s)
```

### BFS (Breadth-First Search)

```python
class BFS:
    def __init__(self, g, s):
        self.g, self.s = g, s
        self.visited = [False for _ in range(g.V)]
        self.fromVertex = [None for _ in range(g.V)]
        self.distance = [None for _ in range(g.V)]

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

- **BFS는 최소 간선수 경로를 찾음** (출발지로부터의 거리 순으로 탐색하므로)

### Multiple-source BFS

```python
class MultiSourceBFS:
    def __init__(self, g, sList):
        self.g = g
        self.visited = [False for _ in range(g.V)]
        self.fromVertex = [None for _ in range(g.V)]
        self.distance = [None for _ in range(g.V)]

        queue = deque()
        for s in sList:  # 모든 출발점을 queue에 넣고 시작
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

**왜 필요한가?**
1. 정점의 집합에서 목적지까지 최단 경로 찾기 (예: WordNet)
2. 같은 시간에 더 다양한 정점과 경로 탐색 (예: Web Crawling)

**참고**: multi-source DFS는 의미가 없음
- DFS(0) → DFS(6) = msDFS(0, 6) 이므로
- DFS는 '병렬' 탐색하는 방법이 아니므로

---

## 4. Digraph 탐색의 활용 예

### (1) 프로그램의 Control-flow 분석

프로그램의 흐름 분석: 프로그램이 수행될 수 있는 여러 가능한 경우를 (프로그램을 실행하지 않고, **static analysis/정적 분석**) 분석해서 프로그래머가 했을 법한 실수를 확인해 알려줌

**탐지 가능한 문제:**
- **Unreachable code**: 시작 명령어로부터 도달 불가능한 명령어
- **무한 loop**

```python
a = 3
b = 0
for i in range(a):
    b += a
    a *= 2
...
while a <= 10000:  # 앞 코드에 의해 항상 a > 10000이면 unreachable
    print(a)
    a *= 2
```

모든 프로그램은 digraph로 표현 가능:
- 정점: 명령어
- 간선 v-w: 실행 순서 (명령어 v 후 w 실행)

### (2) Garbage Collection

동적으로 메모리 할당한 객체들은 digraph로 표현 가능:
- 정점: 객체 (객체가 점유한 메모리)
- 간선 v-w: 참조 관계 (객체 v가 w를 참조)
- root에 인접한 정점: 프로그램에서 바로 접근 가능한 변수가 참조하는 객체

**주기적으로 수행:**
1. Root에서 도달 가능한 객체 확인
2. Root에서 **도달 불가능한 객체는 메모리에서 삭제**

많은 프로그래밍 언어의 가상머신에서 지원 (예: Java, Python)

**순환 참조 문제:**
- Reference count만으로는 순환 참조하는 덩어리 전체가 garbage인 경우 탐지 어려움
- BFS/DFS 방식 사용 (예: Java/.NET) 또는 cycle detection과 함께 사용 (예: CPython)

### (3) Web Crawling (BFS Preferred)

출발지 주소 s에서 시작해 링크된 모든 사이트 탐색

**왜 BFS를 선호하나?**
- DFS: 한 도메인에 오래 빠져 탐색 정체됨
- BFS: 한 branch만 깊이 파지 않고 여러 branch를 돌아가며 탐색
- **같은 시간에 더 다양한 도메인 발견 가능**

**Multi-source BFS가 더 좋은 이유:**
- 같은 시간에 더 다양한 도메인 발견 가능
- 한 source에서 정체되거나 막다른 길에 다다르더라도 다른 source에서 계속 새로운 주소 탐색 가능

```python
import re
import requests
from collections import deque

webaddrPattern = re.compile("https://(?:\\w+\\.)+(?:\\w+)")

def webCrawl(roots, maxDepth=1):
    queue = deque()
    discovered = {}

    for v in roots:
        queue.append(v)
        discovered[v] = 0

    while len(queue) > 0:
        v = queue.popleft()
        depth = discovered[v]
        if depth > maxDepth: break

        try:
            resp = requests.get(v)
            if resp.status_code == 200:
                print(v, f"(depth={depth})")
                for w in webaddrPattern.findall(resp.text):
                    if w not in discovered:
                        discovered[w] = depth + 1
                        queue.append(w)
        except requests.exceptions.ConnectionError:
            pass
```

---

## 5. Topological Sort (위상 정렬)

### 정의

- **Cycle 없는** digraph에서
- **Topological order**: v → w 경로 있다면 v 후에 w 오도록 하는 순서
- **Topological sort**: Topological order 순으로 정점 나열하는 것

### 왜 "Topological"이라 부르나?

- Topology: 연결 상태, 지형
- 정점이 지역/지대를 의미하고, v → w가 물이 흐르는 방향일 때
- "이들 지역을 높이 순으로 정렬하면?" 에 대한 답

### 활용

1. **Task (Job) Scheduling**: 여러 작업 간 선후 관계 있을 때, 이를 따르도록 수행 순서 정하기
2. **Strongly-connected component 찾기**
3. **Cycle 없는 digraph에서 최단경로 찾기**

### 특징

- 같은 그래프에 대해 **여러 topological order 존재 가능**
- Cycle이 있다면 topological order의 규칙에 맞는 답이 **하나도 나올 수 없음**
  - 원소 간 'total order'가 깨어져서 정렬하지 못하는 경우와 유사 (예: 가위-바위-보)

### 알고리즘: DFS 기반

**핵심 아이디어:**
- 물을 흘려 보내서 **가득 차는 역순**으로 기록
- DFS에서 정점 v로부터 더는 방문할 정점이 없어 **반환해서 돌아 나올 때**, 정점 v를 역순으로 기록

**왜 BFS가 아닌 DFS인가?**
- BFS는 같은 거리에 있는 정점 간의 선후관계는 고려하지 않고 임의의 순서로 방문
- DFS는 항상 물이 흐르는 순서를 어기지 않고 탐색 & 아래에 물을 다 채워야만 위에 물을 채움

```python
result = []  # 결과 저장할 리스트 초기화

# Digraph의 각 정점 v에 대해:
#     아직 v를 방문하지 않았다면 DFS(v)

def DFS(v):
    visited[v] = True
    for w in g.adj[v]:
        if not visited[w]:
            DFS(w)
    # v로부터 더는 방문할 곳 없으므로
    result.insert(0, v)  # v를 목록 앞에 추가 (prepend)
```

**참고: BFS로 Topological Sort (Kahn's Algorithm)**
- 순수 BFS는 topological order 순으로 탐색하지 않음
- 변형: indegree = 0인 정점을 queue에 넣고, 방문 후 연결된 정점들의 indegree를 -1
- 하지만 cycle이 있는 그래프에서는 동작하지 않음 (indegree가 0이 되지 않는 정점 발생)

---

## 6. Strongly-Connected Component의 탐지

> 다음 섹션에서 다룰 내용

---

## 7. 실습: Kosaraju-Sharir 알고리즘 구현

> 실습 과제

---

## 핵심 정리

| 탐색 방법 | 특징 | 주요 활용 |
|---------|------|---------|
| DFS | 깊이 우선, 재귀적 | Topological Sort, SCC |
| BFS | 너비 우선, 최단 경로 | Web Crawling, 최소 간선 경로 |
| msBFS | 여러 출발점에서 동시 탐색 | Web Crawling, WordNet |

| 알고리즘 | 시간 복잡도 |
|--------|----------|
| DFS/BFS | O(V + E) |
| Topological Sort | O(V + E) |

---

*Copyright © by Sihyung Lee - All rights reserved.*
