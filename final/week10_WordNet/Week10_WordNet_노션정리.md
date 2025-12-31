# Week 10: WordNet

> DAG, Synset, SCA (Shortest Common Ancestor), SAP, Multi-source BFS

---

## 📚 목차
1. [핵심 개념](#핵심-개념)
2. [알고리즘](#알고리즘)
3. [코드 구현](#코드-구현)
4. [퀴즈 문제](#퀴즈-문제)

---


## 핵심 개념

# WordNet 시험 대비 이론 정리

## 목차
1. [Cycle Detection (사이클 탐지)](#1-cycle-detection-사이클-탐지)
2. [DAG (Directed Acyclic Graph)](#2-dag-directed-acyclic-graph)
3. [SAP (Shortest Ancestral Path)](#3-sap-shortest-ancestral-path)
4. [WordNet 구조](#4-wordnet-구조)
5. [Outcast 알고리즘](#5-outcast-알고리즘)
6. [예상 시험 문제 유형](#6-예상-시험-문제-유형)

---

## 1. Cycle Detection (사이클 탐지)

### 1.1 무방향 그래프에서의 사이클 탐지

**정의**: 무방향 그래프에서 사이클은 시작 정점에서 출발하여 같은 정점으로 돌아오는 경로를 의미한다.

**탐지 방법**:
- DFS를 사용하여 그래프를 순회
- 이미 방문한 정점을 다시 방문하는 경우(단, 직전 부모 정점이 아닌 경우) 사이클 존재
- 부모 정점을 추적하여 역방향 간선(back edge)을 구분

**알고리즘 원리**:
```
visited = [False] * V
parent = [None] * V

def hasCycle(v, parent):
    visited[v] = True
    for w in adj[v]:
        if not visited[w]:
            if hasCycle(w, v):
                return True
        elif w != parent:  # 방문한 정점인데 부모가 아니면 사이클
            return True
    return False
```

### 1.2 방향 그래프에서의 사이클 탐지

**정의**: 방향 그래프에서는 방향을 따라 이동했을 때 같은 정점으로 돌아오는 경로가 있으면 사이클이 존재한다.

**핵심 아이디어**:
- 단순히 방문 여부만으로는 사이클을 판별할 수 없음
- **재귀 스택(Recursion Stack)**을 사용하여 현재 DFS 경로상에 있는 정점들을 추적
- 현재 DFS 경로에서 이미 방문 중인 정점으로 가는 간선이 발견되면 사이클 존재

**DFS 기반 알고리즘 원리**:

```python
def cycleDetection(g):
    visited = [False] * g.V
    verticesInRecurStack = set()  # 현재 재귀 경로상의 정점들

    def recur(v):
        visited[v] = True
        verticesInRecurStack.add(v)  # 재귀 스택에 추가

        for w in g.adj[v]:
            if w in verticesInRecurStack:  # 재귀 스택에 있는 정점 발견
                return True  # 사이클 존재
            if not visited[w]:
                if recur(w):
                    return True

        verticesInRecurStack.remove(v)  # 재귀 종료 시 제거
        return False

    for v in range(g.V):
        if not visited[v]:
            if recur(v):
                return True
    return False
```

**코드 분석 (Digraph.py 222-241행)**:
- `visited[v]`: v를 이미 방문했는지 여부
- `verticesInRecurStack`: 현재 DFS 재귀 호출 스택에 있는 정점들
- 핵심: `if w in verticesInRecurStack` - 재귀 경로상의 정점으로 가는 간선 발견 시 사이클

**재귀 스택 활용의 중요성**:
```
예시 그래프:
0 → 1
0 → 2
1 → 2

- DFS(0) 시작
  - visited[0] = True, stack = {0}
  - DFS(1) 호출
    - visited[1] = True, stack = {0, 1}
    - 1→2 탐색
    - DFS(2) 호출
      - visited[2] = True, stack = {0, 1, 2}
    - stack에서 1 제거, stack = {0, 2}
  - 0→2 탐색
    - 2는 visited이지만 stack에 없음 → 사이클 아님!
```

### 1.3 시간복잡도

- **시간복잡도**: O(V + E)
  - 모든 정점을 한 번씩 방문: O(V)
  - 모든 간선을 한 번씩 확인: O(E)
- **공간복잡도**: O(V)
  - visited 배열: O(V)
  - 재귀 스택: 최악의 경우 O(V)
  - verticesInRecurStack: O(V)

---

## 2. DAG (Directed Acyclic Graph)

### 2.1 정의 및 특성

**정의**:
- DAG는 **방향 그래프(Directed Graph)**이면서 **사이클이 없는(Acyclic)** 그래프
- Directed Acyclic Graph의 약자

**주요 특성**:
1. 사이클이 없음 - 어떤 정점에서 출발해도 자기 자신으로 돌아올 수 없음
2. 위상 정렬(Topological Sort)이 가능함
3. 의존성 관계를 표현하기에 적합
4. 계층 구조를 나타낼 수 있음

**Rooted DAG**:
- 정확히 하나의 루트(root) 정점이 존재하는 DAG
- 루트: outdegree = 0인 정점 (다른 정점으로 가는 간선이 없음)
- 모든 정점에서 루트로 가는 경로가 존재
- WordNet은 Rooted DAG 구조를 사용

### 2.2 DAG 판별 방법

**방법 1: Cycle Detection 활용**
```python
def isDAG(g):
    return not cycleDetection(g)
```

**방법 2: Topological Sort with Cycle Detection**
```python
def topologicalSortWithCycleDetection(g):
    visited = [False] * g.V
    reverseList = []
    verticesInRecurStack = set()

    def recur(v):
        visited[v] = True
        verticesInRecurStack.add(v)

        for w in g.adj[v]:
            if w in verticesInRecurStack:  # 사이클 발견
                return True
            if not visited[w]:
                if recur(w):
                    return True

        reverseList.append(v)  # 후위 순서로 추가
        verticesInRecurStack.remove(v)
        return False

    for v in range(g.V):
        if not visited[v]:
            if recur(v):
                return None  # 사이클 있음 → DAG 아님

    reverseList.reverse()
    return reverseList  # DAG임
```

**코드 분석 (Digraph.py 194-219행)**:
- Topological Sort를 수행하면서 동시에 사이클 검사
- 사이클 발견 시 None 반환
- 성공 시 위상 정렬된 정점 리스트 반환

### 2.3 DAG의 응용

**1. 의존성 관리**
- 소프트웨어 패키지 의존성
- 빌드 시스템 (Makefile)
- 모듈 import 순서

**2. 스케줄링**
- 작업 순서 결정
- 프로젝트 관리 (PERT/CPM)
- 수강 신청 선후수 관계

**3. 데이터 처리 파이프라인**
- ETL (Extract-Transform-Load) 프로세스
- MapReduce 작업 흐름
- 데이터 흐름 그래프

**4. 계층 구조 표현**
- 상속 관계 (클래스 계층)
- 분류 체계 (Taxonomy)
- **WordNet의 의미 계층 구조**

---

## 3. SAP (Shortest Ancestral Path)

### 3.1 공통 조상의 정의

**조상(Ancestor)**:
- 방향 그래프에서 정점 v의 조상은 v에서 도달 가능한 모든 정점
- 즉, v → ... → w 경로가 존재하면 w는 v의 조상

**공통 조상(Common Ancestor)**:
- 두 정점 A, B의 공통 조상은 A와 B 모두의 조상인 정점
- 즉, A → ... → C와 B → ... → C 경로가 모두 존재하는 정점 C

**예시**:
```
    0
   / \
  1   2
   \ /
    3

- 정점 1의 조상: {0}
- 정점 2의 조상: {0}
- 정점 3의 조상: {0, 1, 2}
- 1과 2의 공통 조상: {0}
- 1과 3의 공통 조상: {0, 1}
```

### 3.2 최단 조상 경로의 정의

**SAP (Shortest Ancestral Path)**:
- 두 정점 집합 A = {a1, a2, ...}, B = {b1, b2, ...}에 대해
- 임의의 ai ∈ A, bj ∈ B, 공통 조상 c에 대한 경로 거리
- distance = length(ai → c) + length(bj → c)
- 이 거리를 최소화하는 공통 조상 c와 최소 거리를 찾는 문제

**반환값**:
- (ancestor, distance)
- ancestor: 최단 경로의 공통 조상
- distance: 최단 경로의 길이

### 3.3 양방향 BFS 알고리즘 원리

**핵심 아이디어**:
- A 집합과 B 집합에서 **동시에** BFS를 수행
- 두 BFS가 만나는 지점이 공통 조상
- 가장 먼저 만나는 지점이 최단 경로

**알고리즘 단계**:

```python
def sap(g, aList, bList):
    # 1. 초기화
    aSet = set(aList)
    bSet = set(bList)

    # 2. 교집합 확인 (거리 0인 경우)
    common = aSet & bSet
    if common:
        return (list(common)[0], 0)

    # 3. 방문 배열 및 큐 초기화
    visitedA = [None] * g.V  # A에서의 거리
    visitedB = [None] * g.V  # B에서의 거리
    q = deque()

    # 4. A 집합의 모든 정점을 큐에 추가
    for v in aList:
        visitedA[v] = 0
        q.append(('A', v, 0))

    # 5. B 집합의 모든 정점을 큐에 추가
    for v in bList:
        visitedB[v] = 0
        q.append(('B', v, 0))

    # 6. 양방향 BFS
    minDist = infinity
    ancestor = None

    while q:
        src, v, dist = q.popleft()

        # Early termination 최적화
        if dist >= minDist:
            break

        for w in g.adj[v]:
            if src == 'A':  # A 방향에서 탐색
                if visitedA[w] is None:
                    visitedA[w] = dist + 1
                    q.append(('A', w, dist + 1))

                    # B에서도 방문했는지 확인
                    if visitedB[w] is not None:
                        total = visitedA[w] + visitedB[w]
                        if total < minDist:
                            minDist = total
                            ancestor = w

            else:  # B 방향에서 탐색
                if visitedB[w] is None:
                    visitedB[w] = dist + 1
                    q.append(('B', w, dist + 1))

                    # A에서도 방문했는지 확인
                    if visitedA[w] is not None:
                        total = visitedA[w] + visitedB[w]
                        if total < minDist:
                            minDist = total
                            ancestor = w

    return (ancestor, minDist)
```

**동작 과정 예시**:
```
그래프:
    0
   / \
  1   2
   \ /
    3

aList = [3], bList = [2]

Step 1: 초기화
- visitedA[3] = 0, visitedB[2] = 0
- queue = [('A', 3, 0), ('B', 2, 0)]

Step 2: ('A', 3, 0) 처리
- 3의 인접 정점: 1, 2
- visitedA[1] = 1, visitedA[2] = 1
- 2를 방문하는데 visitedB[2] = 0이므로
  total = visitedA[2] + visitedB[2] = 1 + 0 = 1
  minDist = 1, ancestor = 2

Step 3: ('B', 2, 0) 처리
- 2의 인접 정점: 0
- visitedB[0] = 1
- 0은 visitedA에서 방문 안함

Step 4: 결과
- (ancestor=2, distance=1)
```

### 3.4 최적화 기법 (Early Termination)

**코드 분석 (Digraph.py 273-274행)**:
```python
if dist >= minDist:
    break
```

**최적화 원리**:
- BFS는 거리 순으로 정점을 방문
- 현재 처리 중인 정점의 거리가 이미 찾은 최소 거리 이상이면
- 이후 방문할 정점들은 더 먼 거리이므로 더 나은 답을 찾을 수 없음
- 따라서 즉시 종료

**효과**:
- 불필요한 탐색을 줄여 성능 향상
- 특히 그래프가 클 때 효과적
- 최악의 경우에도 정확도는 유지됨

### 3.5 시간복잡도 분석

**일반적인 BFS**:
- 시간복잡도: O(V + E)
- 모든 정점 방문, 모든 간선 탐색

**양방향 BFS의 SAP**:
- 최악의 경우: O(V + E)
  - 두 방향 모두 전체 그래프 탐색 가능
- 평균적인 경우: O(V + E) 보다 빠름
  - Early termination으로 조기 종료
- 공간복잡도: O(V)
  - visitedA, visitedB, queue

**단일 BFS와의 비교**:
- 단일 BFS를 여러 번 수행하는 방법: O(|A| × (V + E))
- 양방향 BFS: O(V + E)
- 훨씬 효율적!

---

## 4. WordNet 구조

### 4.1 WordNet이란?

**정의**:
- WordNet은 영어 어휘의 **의미론적 데이터베이스**
- 단어들을 의미에 따라 계층적으로 조직화한 시스템
- 프린스턴 대학교에서 개발

**목적**:
- 단어 간의 의미 관계 표현
- 자연어 처리 (NLP) 응용
- 의미 유사도 계산
- 단어 의미 중의성 해소

**특징**:
- 명사, 동사, 형용사, 부사를 모두 포함
- 다양한 의미 관계 표현 (동의어, 반의어, 상위어 등)
- 이 과제에서는 명사만 다룸

### 4.2 Synset (동의어 집합) 개념

**정의**:
- Synset은 **동의어 집합(Synonym Set)**의 약자
- 같은 개념을 나타내는 단어들의 집합
- 각 Synset은 하나의 개념(의미)을 나타냄

**예시**:
```
Synset 1: {board, plank}
- 의미: 두꺼운 판자

Synset 2: {board, committee}
- 의미: 위원회

같은 단어 "board"이지만 다른 Synset에 속함
→ 다른 의미를 가짐
```

**구현 (Digraph.py 302-316행)**:
```python
self.synsets = []           # 각 인덱스가 하나의 Synset
self.nounToIndex = {}       # 단어 → Synset 인덱스들

# synsets.txt 파일 형식:
# id,synset,gloss
# 0,board plank,a stout length of wood
# 1,board committee,a committee

for word in synset.split():
    if word not in self.nounToIndex:
        self.nounToIndex[word] = []
    self.nounToIndex[word].append(synset_id)
```

**특징**:
- 하나의 단어는 여러 Synset에 속할 수 있음 (다의어)
- 각 Synset은 그래프의 정점(vertex)으로 표현됨

### 4.3 Hypernym (상위어) 관계

**정의**:
- Hypernym은 **상위어** 또는 **일반화된 개념**
- "is-a" 관계를 나타냄
- 반대 개념: Hyponym (하위어)

**예시**:
```
animal (동물)
  ↑ hypernym
mammal (포유류)
  ↑ hypernym
dog (개)

- dog의 hypernym: mammal
- mammal의 hypernym: animal
- dog는 mammal의 일종
- mammal은 animal의 일종
```

**그래프 표현**:
- Hypernym 관계는 방향 간선으로 표현
- 방향: 하위 개념 → 상위 개념
- dog → mammal → animal

**구현 (Digraph.py 320-329행)**:
```python
# hypernyms.txt 파일 형식:
# synset_id,hypernym_id1,hypernym_id2,...
# 3,1
# 4,1,2

for line in file:
    tokens = line.split(',')
    v = int(tokens[0])  # 하위 synset
    for idx in range(1, len(tokens)):
        w = int(tokens[idx])  # 상위 synset
        self.g.addEdge(v, w)  # v → w
```

### 4.4 Rooted DAG 구조의 의미

**WordNet의 그래프 구조**:
1. **방향 그래프 (Directed)**:
   - Hypernym 관계는 방향성이 있음
   - 하위어 → 상위어

2. **비순환 (Acyclic)**:
   - 사이클이 없어야 함
   - 순환 정의를 방지
   - 예: A는 B의 상위어, B는 A의 상위어 (모순!)

3. **Rooted (단일 루트)**:
   - 정확히 하나의 최상위 개념(root)이 존재
   - 일반적으로 "entity" (실체)가 루트
   - Outdegree = 0 (더 이상 상위 개념이 없음)

**구조의 의미**:
```
         entity (root, outdegree=0)
           /    \
     physical  abstract
       /  \        \
   object living   idea
    /        \
  tool     animal
   /          \
hammer      mammal
              /  \
           dog  cat
```

**장점**:
- 모든 개념이 하나의 계층 구조로 통합
- 임의의 두 개념 간 공통 상위 개념 존재 보장
- 의미적 거리 계산 가능
- 명확한 포함 관계 표현

### 4.5 유효성 검증 조건

**WordNet 그래프가 유효하려면**:

**조건 1: 정확히 하나의 루트**
```python
# 코드 분석 (Digraph.py 333-338행)
numVerticesWithZeroOutdegree = 0
for v in range(self.g.V):
    if self.g.outDegree(v) == 0:
        numVerticesWithZeroOutdegree += 1

if numVerticesWithZeroOutdegree != 1:
    raise Exception(f"The graph has {numVerticesWithZeroOutdegree} vertices with outdegree=0")
```

**이유**:
- 루트가 0개: 모든 개념이 더 상위 개념을 가짐 → 사이클 가능성
- 루트가 2개 이상: 계층 구조가 분리됨 → 일부 개념 간 공통 조상 없음

**조건 2: 사이클 없음**
```python
# 코드 분석 (Digraph.py 340행)
if cycleDetection(self.g):
    raise Exception("The graph contains a cycle")
```

**이유**:
- 사이클 존재 시 순환 정의 발생
- 예: A는 B의 상위어, B는 C의 상위어, C는 A의 상위어
- 논리적 모순

**검증 프로세스**:
1. 그래프 생성 (synsets, hypernyms 읽기)
2. Outdegree = 0인 정점 개수 확인
3. 사이클 검사 수행
4. 조건 불만족 시 예외 발생

---

## 5. Outcast 알고리즘

### 5.1 문제 정의

**Outcast**:
- 주어진 단어 집합에서 **가장 관련 없는(이질적인)** 단어를 찾는 문제
- 의미적으로 다른 단어들과 거리가 먼 단어

**입력**:
- WordNet 객체
- 단어 집합 {w1, w2, ..., wn}

**출력**:
- Outcast 단어
- 총 거리 합
- 입력 단어 집합

**예시**:
```
입력: {apple, pear, peach, banana, zebra}

- apple, pear, peach, banana: 모두 과일 (의미적으로 가까움)
- zebra: 동물 (의미적으로 멀음)

출력: zebra
```

### 5.2 알고리즘 동작 원리

**핵심 아이디어**:
- 각 단어에 대해 다른 모든 단어와의 거리 합을 계산
- 거리 합이 가장 큰 단어가 outcast

**알고리즘 단계**:

```python
def outcast(wordNet, wordFileName):
    # 1. 단어 집합 읽기
    words = set()
    for line in file:
        words.update(line.split())

    # 2. 각 단어에 대한 거리 합 계산
    maxDistance = -1
    maxDistanceWord = None

    for nounA in words:
        distanceSum = 0

        # 다른 모든 단어와의 거리 합
        for nounB in words:
            if nounA != nounB:
                _, distance = wordNet.sap(nounA, nounB)
                distanceSum += distance

        # 최대값 갱신
        if distanceSum > maxDistance:
            maxDistance = distanceSum
            maxDistanceWord = nounA

    return maxDistanceWord, maxDistance, words
```

**코드 분석 (Digraph.py 357-379행)**:
- 파일에서 단어들을 읽어 set에 저장
- 이중 루프로 모든 단어 쌍의 거리 계산
- SAP를 사용하여 의미적 거리 측정
- 거리 합이 최대인 단어를 outcast로 선정

**동작 예시**:
```
words = {apple, banana, potato, table}

apple의 거리 합:
- sap(apple, banana) = 2
- sap(apple, potato) = 2
- sap(apple, table) = 10
- 합계 = 14

banana의 거리 합:
- sap(banana, apple) = 2
- sap(banana, potato) = 2
- sap(banana, table) = 10
- 합계 = 14

potato의 거리 합:
- sap(potato, apple) = 2
- sap(potato, banana) = 2
- sap(potato, table) = 10
- 합계 = 14

table의 거리 합:
- sap(table, apple) = 10
- sap(table, banana) = 10
- sap(table, potato) = 10
- 합계 = 30 (최대)

→ outcast = table
```

### 5.3 시간복잡도

**분석**:
- n = 단어 개수
- V = WordNet의 정점 수
- E = WordNet의 간선 수

**계산**:
- 외부 루프: O(n)
- 내부 루프: O(n)
- 각 SAP 호출: O(V + E)
- **전체 시간복잡도**: O(n² × (V + E))

**최적화 가능성**:
- 거리는 대칭적 (distance(A, B) = distance(B, A))
- 따라서 n²/2번만 계산해도 됨
- 하지만 점근적 복잡도는 동일

**실제 성능**:
- n이 작은 경우 (5-11개): 매우 빠름
- WordNet 전체 그래프에서도 효율적
- SAP의 early termination이 성능에 큰 영향

---

## 6. 예상 시험 문제 유형

### 6.1 사이클 존재 여부 판별

**문제 유형 1: 방향 그래프의 사이클 탐지**

**예제**:
```
그래프:
0 → 1
1 → 2
2 → 0
3 → 1

질문: 이 그래프에 사이클이 있는가?
```

**풀이**:
```
DFS(0) 시작:
- visited[0] = True, stack = {0}
- 0 → 1 탐색
  - visited[1] = True, stack = {0, 1}
  - 1 → 2 탐색
    - visited[2] = True, stack = {0, 1, 2}
    - 2 → 0 탐색
      - 0은 stack에 있음 → 사이클 발견!

답: 사이클 있음 (0 → 1 → 2 → 0)
```

**문제 유형 2: DAG 판별**

**예제**:
```
그래프:
0 → 1
0 → 2
1 → 3
2 → 3

질문: 이 그래프는 DAG인가?
```

**풀이**:
```
사이클 검사:
- DFS(0): 0 → 1 → 3 (사이클 없음)
- DFS(0): 0 → 2 → 3 (사이클 없음)
- 모든 경로에서 사이클 없음

답: DAG임 (방향 비순환 그래프)
```

### 6.2 SAP 거리 계산

**문제 유형 1: 단일 정점 간 SAP**

**예제**:
```
그래프:
    0
   / \
  1   2
   \ /
    3

질문: sap(3, 2)의 거리는?
```

**풀이**:
```
A = {3}, B = {2}

양방향 BFS:
- visitedA[3] = 0
- visitedB[2] = 0

3에서 탐색:
- 3 → 1: visitedA[1] = 1
- 3 → 2: visitedA[2] = 1
  - visitedB[2] = 0이므로
  - total = 1 + 0 = 1
  - ancestor = 2

답: (ancestor=2, distance=1)
```

**문제 유형 2: 다중 정점 간 SAP**

**예제**:
```
그래프:
      0
     /|\
    1 2 3
     \|/
      4

질문: sap({1, 2}, {3, 4})의 거리는?
```

**풀이**:
```
A = {1, 2}, B = {3, 4}

초기화:
- visitedA[1] = 0, visitedA[2] = 0
- visitedB[3] = 0, visitedB[4] = 0

탐색:
- 1 → 0: visitedA[0] = 1
- 2 → 0: visitedA[0] = 1 (이미 방문)
- 3 → 0: visitedB[0] = 1
  - visitedA[0] = 1이므로
  - total = 1 + 1 = 2
  - ancestor = 0

답: (ancestor=0, distance=2)
```

### 6.3 WordNet 구조 이해 문제

**문제 유형 1: Rooted DAG 유효성**

**예제**:
```
그래프 A:
outdegree가 0인 정점: 2개

질문: 유효한 WordNet 구조인가?
```

**풀이**:
```
WordNet 조건:
1. 정확히 하나의 루트 (outdegree = 0)
2. 사이클 없음

그래프 A는 조건 1을 위반 (루트가 2개)

답: 유효하지 않음
```

**문제 유형 2: Hypernym 관계**

**예제**:
```
Synsets:
0: dog
1: mammal
2: animal
3: cat

Hypernyms:
0 → 1
1 → 2
3 → 1

질문 1: dog의 조상은?
질문 2: dog와 cat의 공통 조상은?
```

**풀이**:
```
질문 1:
- dog → mammal → animal
- 조상: {1 (mammal), 2 (animal)}

질문 2:
- dog의 조상: {1, 2}
- cat의 조상: {1, 2}
- 공통 조상: {1 (mammal), 2 (animal)}
- 최근 공통 조상(LCA): 1 (mammal)
```

**문제 유형 3: Outcast 계산**

**예제**:
```
단어 집합: {apple, pear, table}

SAP 거리:
- sap(apple, pear) = 2
- sap(apple, table) = 8
- sap(pear, table) = 8

질문: Outcast는?
```

**풀이**:
```
apple의 거리 합:
- distance(apple, pear) = 2
- distance(apple, table) = 8
- 합계 = 10

pear의 거리 합:
- distance(pear, apple) = 2
- distance(pear, table) = 8
- 합계 = 10

table의 거리 합:
- distance(table, apple) = 8
- distance(table, pear) = 8
- 합계 = 16 (최대)

답: table
```

### 6.4 복잡도 분석 문제

**예제**:
```
질문 1: 방향 그래프 G(V, E)에서 사이클 탐지의 시간복잡도는?
질문 2: WordNet에서 outcast 계산의 시간복잡도는? (n개 단어)
```

**풀이**:
```
질문 1:
- DFS로 모든 정점 방문: O(V)
- 모든 간선 검사: O(E)
- 답: O(V + E)

질문 2:
- 단어 쌍 개수: O(n²)
- 각 쌍마다 SAP 수행: O(V + E)
- 답: O(n² × (V + E))
```

---

## 핵심 요약

### 반드시 암기할 개념

1. **사이클 탐지**:
   - 재귀 스택을 사용한 DFS
   - 재귀 경로상의 정점으로 가는 간선 = 사이클

2. **DAG**:
   - 방향 비순환 그래프
   - 위상 정렬 가능
   - Rooted DAG는 루트가 정확히 1개

3. **SAP**:
   - 양방향 BFS로 최단 공통 조상 경로 계산
   - Early termination 최적화
   - 시간복잡도 O(V + E)

4. **WordNet**:
   - Synset = 동의어 집합
   - Hypernym = 상위어 관계
   - Rooted DAG 구조 (루트 1개, 사이클 없음)

5. **Outcast**:
   - 거리 합이 최대인 단어
   - 시간복잡도 O(n² × (V + E))

### 시험 대비 체크리스트

- [ ] 재귀 스택을 이용한 사이클 탐지 원리 이해
- [ ] DAG와 일반 그래프의 차이 설명 가능
- [ ] 양방향 BFS의 동작 과정 추적 가능
- [ ] SAP 거리 계산 연습
- [ ] WordNet 유효성 조건 암기
- [ ] Outcast 알고리즘 구현 가능
- [ ] 각 알고리즘의 시간복잡도 분석 가능

---

**작성 완료**: 2025년 기말고사 대비 WordNet 이론 정리
**참고 코드**: `/Volumes/samsd/workspace_v2/algorithm2/final/week10_WordNet/[WordNet] [code]/Digraph.py`

---

## 기출 퀴즈 문제 (필수 암기)

### 문제 1: Python Dictionary 사용 ⭐️⭐️⭐️

**문제:**
```python
st = {"blue":[1,3,5], "red":[2,4,6], "purple":[7,8]}
if "white" in st: print("white in st")
else: print("white NOT in st")
print(st["blue"])
st["red"].append(9)
print(st["red"])
```

**정답:**
```
white NOT in st
[1, 3, 5]
[2, 4, 6, 9]
```

**해설:**
1. `"white" in st`:
   - Dictionary에서 `in` 연산자는 **key의 존재 여부**를 확인
   - "white"는 st의 key에 없으므로 `False`
   - 따라서 `else` 블록 실행 → "white NOT in st" 출력

2. `print(st["blue"])`:
   - key가 "blue"인 value는 `[1, 3, 5]`
   - 리스트를 그대로 출력

3. `st["red"].append(9)`:
   - key "red"의 value는 리스트 `[2, 4, 6]`
   - 리스트의 `append()` 메서드로 9를 추가
   - `[2, 4, 6, 9]`로 변경됨
   - `print(st["red"])`로 변경된 리스트 출력

**핵심 포인트:**
- Dictionary의 `in` 연산: key 존재 확인
- Value가 리스트인 경우: 리스트 메서드 사용 가능
- `append()`는 원본 리스트를 직접 수정 (in-place)

---

### 문제 2: Python Set 사용 ⭐️⭐️

**문제:**
```python
colorWords = {'red', 'black', 'white', 'blue', 'yellow'}
for w1 in colorWords:
    for w2 in colorWords:
        if w1 != w2: print(w1, w2)
```

**정답:**
```
집합에 속한 모든 두 단어의 쌍을 출력한다. (두 단어가 같은 경우는 제외)
```

**출력 예시 (순서는 보장되지 않음):**
```
red black
red white
red blue
red yellow
black red
black white
black blue
...
(총 5 × 4 = 20개의 순서쌍)
```

**해설:**
- `colorWords`는 Set이므로 순서가 없음
- 외부 루프: 각 단어 w1을 순회
- 내부 루프: 각 단어 w2를 순회
- `w1 != w2` 조건: 자기 자신과의 쌍은 제외
- 결과: 모든 서로 다른 단어 쌍 출력
- (red, black)과 (black, red)는 서로 다른 쌍으로 모두 출력됨

**핵심 포인트:**
- Set은 순서가 없어 출력 순서가 매번 다를 수 있음
- 이중 루프로 n² 개의 조합 생성 (자기 자신 제외하면 n(n-1)개)
- Outcast 알고리즘에서 모든 단어 쌍의 거리를 계산할 때 이런 패턴 사용

---

### 문제 3: Multi-source BFS ⭐️⭐️⭐️

**문제:**
Digraph의 여러 정점 {v1, v2, ..., vk} 중에서 정점 x까지의 거리가 가장 짧은 정점을 찾을 때 사용하는 탐색 방법은?

**정답:**
```
Multi-source BFS (여러 출발점에서 동시에 BFS 수행)
```

**해설:**
- **일반 BFS**: 하나의 출발점에서 다른 모든 정점까지의 최단 거리 계산
- **Multi-source BFS**: 여러 출발점 {v1, v2, ..., vk}를 모두 큐에 넣고 동시에 BFS 시작

**알고리즘 원리:**
```python
# 일반 BFS
queue.append(source)
visited[source] = True
distance[source] = 0

# Multi-source BFS
for s in sources:  # 여러 출발점
    queue.append(s)
    visited[s] = True
    distance[s] = 0

# 이후 BFS 진행은 동일
while queue:
    v = queue.popleft()
    for w in adj[v]:
        if not visited[w]:
            queue.append(w)
            visited[w] = True
            distance[w] = distance[v] + 1
```

**동작 예시:**
```
그래프:
    0
   /|\
  1 2 3
   \|/
    4

sources = {1, 3}, target = 0

초기 큐: [(1, 0), (3, 0)]  # (정점, 거리)
- 1에서 0까지: 거리 1
- 3에서 0까지: 거리 1
- 최단 거리: 1 (둘 다 같음)

sources = {1, 3}, target = 4

초기 큐: [(1, 0), (3, 0)]
- 1에서 4까지: 1 → 2 → 4 = 거리 2
- 3에서 4까지: 3 → 4 = 거리 1
- 최단 거리: 1 (정점 3에서)
```

**핵심 포인트:**
- SAP 알고리즘의 핵심 기법
- 여러 출발점에서 동시에 탐색하여 효율성 향상
- 목적지에 처음 도달하는 순간이 최단 거리

---

### 문제 4: Cycle Detection ⭐️⭐️⭐️

**문제:**
다음 두 그래프에 대해 `cycleDetection()` 함수를 수행한 결과를 쓰시오.

**그래프 1 (왼쪽 - DAG):**
```
0 → 1 → 2
    ↓
    3
```

**그래프 2 (오른쪽 - 사이클 있음):**
```
0 → 1 → 3 → 2 → 4
        ↑       ↓
        └───────┘
```

**정답:**
- 그래프 1: `False` (사이클 없음)
- 그래프 2: `True` (사이클 존재)

**상세 해설:**

**그래프 1 분석:**
```
DFS 탐색 과정:
1. DFS(0) 시작
   - visited[0] = True
   - stack = {0}
   - 0의 인접 정점: 1

2. DFS(1) 호출
   - visited[1] = True
   - stack = {0, 1}
   - 1의 인접 정점: 2, 3

3. DFS(2) 호출
   - visited[2] = True
   - stack = {0, 1, 2}
   - 2의 인접 정점: 없음
   - DFS(2) 종료, stack에서 2 제거
   - stack = {0, 1}

4. DFS(3) 호출
   - visited[3] = True
   - stack = {0, 1, 3}
   - 3의 인접 정점: 없음
   - DFS(3) 종료, stack에서 3 제거
   - stack = {0, 1}

5. 모든 탐색 완료
   - 재귀 스택에 있는 정점으로 가는 간선 발견 안 됨
   - 사이클 없음

결과: False (DAG)
```

**그래프 2 분석:**
```
간선 정보:
- 0 → 1
- 1 → 3
- 3 → 2
- 2 → 4
- 4 → 1  ← 사이클을 만드는 간선!

DFS 탐색 과정:
1. DFS(0) 시작
   - visited[0] = True
   - stack = {0}

2. DFS(1) 호출
   - visited[1] = True
   - stack = {0, 1}

3. DFS(3) 호출
   - visited[3] = True
   - stack = {0, 1, 3}

4. DFS(2) 호출
   - visited[2] = True
   - stack = {0, 1, 3, 2}

5. DFS(4) 호출
   - visited[4] = True
   - stack = {0, 1, 3, 2, 4}
   - 4의 인접 정점: 1
   - 1을 확인: visited[1] = True이고, 1 in stack = True
   - **사이클 발견!**

사이클 경로: 1 → 3 → 2 → 4 → 1

결과: True (사이클 존재)
```

**핵심 포인트:**
1. **visited 배열만으로는 부족:**
   - visited[w] = True라도 사이클이 아닐 수 있음
   - 예: 교차 간선(cross edge)이나 전방 간선(forward edge)

2. **재귀 스택(onStack) 필수:**
   - `w in verticesInRecurStack`: w가 **현재 DFS 경로**에 있는가?
   - 현재 경로에 있는 정점으로 가는 간선 = 후방 간선(back edge) = 사이클

3. **코드의 핵심 부분:**
```python
for w in g.adj[v]:
    if w in verticesInRecurStack:  # ← 이 조건이 핵심!
        return True  # 사이클 발견
    if not visited[w]:
        if recur(w):
            return True
```

4. **"아직 반환 안 한" 의미:**
   - 정점이 재귀 스택에 있다 = 그 정점의 DFS 호출이 아직 종료되지 않음
   - 즉, 그 정점에서 시작한 탐색 경로가 아직 진행 중
   - 그 정점으로 돌아가면 사이클 형성


---

## 📝 퀴즈 문제

# Week 10 - WordNet 퀴즈

## Part 1: WordNet 기초 개념 (pp.1-30)

### Q1. Synset 이해
**"love"와 "passion"은 WordNet에서 같은 정점일까, 다른 정점일까?**

<details>
<summary>정답</summary>
같은 정점 (같은 synset에 속함 - 동의어 집합)
</details>

---

### Q2. 간선 방향
**"lion"과 "cat(고양이과)" 간 간선의 방향은?**

<details>
<summary>정답</summary>
lion → cat (하위어에서 상위어 방향, is-a 관계)
</details>

---

### Q3. 다중 상위어
**"apple"은 "fruit"에도 포함된다고 할 수 있는가?**

<details>
<summary>정답</summary>
예. apple → pome → fruit 경로로 연결됨 (transitive relationship)
</details>

---

### Q4. T/F - 의미와 거리
**WordNet의 단어들은 의미가 비슷할수록 가까이 떨어져 있다.**

<details>
<summary>정답</summary>
True - 의미적으로 유사한 단어들은 그래프에서 가까운 거리에 위치
</details>

---

### Q5. 빈칸 채우기 - Synset 예시
**{desk, ( )}에서 빈 칸에 들어갈 단어는?**

<details>
<summary>정답</summary>
table (책상과 동의어인 테이블)
</details>

---

### Q6. Cycle 부재 이유
**WordNet에는 왜 cycle이 없을까?**

<details>
<summary>정답</summary>
is-a 관계의 특성상 cycle이 생길 수 없음. A is-a B이고 B is-a A이면 A=B가 되어 모순. 따라서 WordNet은 DAG(Directed Acyclic Graph)
</details>

---

### Q7. 빈칸 채우기 - Entity
**Every WordNet word is a ( ).**

<details>
<summary>정답</summary>
entity - 모든 단어가 궁극적으로 entity(38003번 정점)로 연결됨
</details>

---

### Q8. 동음이의어
**같은 단어가 여러 다른 정점에 나타나는 이유는?**

<details>
<summary>정답</summary>
동음이의어(같은 철자, 다른 의미) 때문. 예: "table"은 가구와 데이터 테이블 두 의미
</details>

---

### Q9. 동음이의어와 부모
**(서로 다른 정점에 있는) 같은 단어라면 부모도 항상 같을까?**

<details>
<summary>정답</summary>
아니오. 의미가 다르므로 부모도 다름. 예: table(가구) → furniture, table(데이터) → arrangement
</details>

---

### Q10. WordNet T/F 5문제
1. **WordNet은 directed graph이다.**
2. **WordNet은 cycle이 있다.**
3. **같은 정점에 있는 단어들은 동의어이다.**
4. **같은 단어가 여러 정점에 나올 수 있다.**
5. **WordNet의 간선 방향은 상위어 → 하위어이다.**

<details>
<summary>정답</summary>
1. True (방향 그래프)
2. False (DAG - cycle 없음)
3. True (synset = 동의어 집합)
4. True (동음이의어)
5. False (하위어 → 상위어 방향)
</details>

---

### Q11. 거리 계산 기준
**거리 계산식에서 0은 어느 단어와의 거리인가?**

<details>
<summary>정답</summary>
자기 자신과의 거리 (distance(a, a) = 0)
</details>

---

### Q12. Outcast 찾기 1
**{파랑, 회색, 빨강, 초록} 중 outcast는?**

<details>
<summary>정답</summary>
회색 - 유채색들 사이에서 무채색이 가장 거리가 멂
</details>

---

### Q13. Outcast 찾기 2
**{파랑, 회색, 무채색, 흰색} 중 outcast는?**

<details>
<summary>정답</summary>
파랑 - 무채색들 사이에서 유채색이 가장 거리가 멂
</details>

---

### Q14. 거리 계산 실습
**distance(dog, cat)을 구하는 과정을 설명하시오.**

<details>
<summary>정답</summary>
1. dog와 cat의 공통 조상 찾기 (carnivore 등)
2. dog → 공통조상 거리 + cat → 공통조상 거리
3. 가장 가까운 공통 조상(SCA)까지의 합이 distance
</details>

---

## Part 2: SCA/SAP 알고리즘 (pp.31-60)

### Q15. Distance 정의 이유
**왜 "가장 가까운 조상까지 거리"를 distance로 사용할까?**

<details>
<summary>정답</summary>
가장 가까운 공통 조상이 두 단어 간 가장 구체적인 공통 의미를 나타내기 때문. 멀리 있는 조상(예: entity)은 너무 추상적
</details>

---

### Q16. 공통 조상 존재성
**WordNet 상 임의의 두 정점 wa, wb 사이에는 항상 공통 조상이 존재하나?**

<details>
<summary>정답</summary>
예. 모든 정점이 궁극적으로 entity(38003)로 연결되므로 최소한 entity는 공통 조상
</details>

---

### Q17. SCA 탐색 방법
**가장 가까운 공통 조상(SCA)과의 경로(SAP)는 DFS vs BFS 중 어떤 방법?**

<details>
<summary>정답</summary>
BFS - 최단 경로를 찾아야 하므로 BFS 사용. DFS는 최단 경로 보장 안 됨
</details>

---

### Q18. Multi-source BFS
**여러 출발지로부터 탐색하려면 어떤 탐색 방법에 기반해야 하나?**

<details>
<summary>정답</summary>
Multi-source BFS - 각 출발점별로 별도의 거리 배열을 유지하며 BFS 수행
</details>

---

### Q19. msBFS 차이점
**일반 BFS와 multi-source BFS의 차이점은?**

<details>
<summary>정답</summary>
- 일반 BFS: 단일 출발점, 하나의 거리 배열
- msBFS: 여러 출발점, 각 출발점별 별도 거리 배열 유지
- msBFS에서 공통 조상 = 모든 출발점의 거리 배열에 값이 있는 정점
</details>

---

### Q20. Entity 정점
**38003번 정점은 어떤 정점일까?**

<details>
<summary>정답</summary>
entity - WordNet의 루트 정점, 모든 명사의 궁극적 상위어
</details>

---

## Part 3: 구현 (pp.61-89)

### Q21. 숫자 목록 필요 이유
**sap(int[] v, int[] w)에서 왜 단일 숫자가 아닌 숫자 목록이 필요한가?**

<details>
<summary>정답</summary>
동음이의어 때문. 하나의 단어(noun)가 여러 정점(synset)에 속할 수 있으므로, 해당 단어의 모든 정점 ID 목록을 전달해야 함
</details>

---

### Q22. 자료구조 선택
**WordNet 구현 시 필요한 자료구조 3가지는?**

<details>
<summary>정답</summary>
1. Digraph - 정점(synset)과 간선(is-a 관계) 저장
2. synsets (리스트) - 인덱스(정점번호)로 synset 단어들 조회
3. nounToIndex (심볼테이블) - 단어로 정점번호 목록 조회
</details>

---

### Q23. isNoun 구현
**isNoun(String noun) 메서드는 어떻게 구현하나?**

<details>
<summary>정답</summary>
nounToIndex 심볼테이블에 noun이 키로 존재하는지 확인
```python
def isNoun(self, noun):
    return noun in self.nounToIndex
```
</details>

---

### Q24. distance 구현
**distance(nounA, nounB) 메서드는 어떻게 구현하나?**

<details>
<summary>정답</summary>
1. nounToIndex에서 각 noun의 정점 목록 조회
2. SAP 객체의 length(v[], w[]) 호출
```python
def distance(self, nounA, nounB):
    v = self.nounToIndex[nounA]
    w = self.nounToIndex[nounB]
    return self.sap.length(v, w)
```
</details>

---

### Q25. Outcast 알고리즘
**outcast(String[] nouns)의 알고리즘을 설명하시오.**

<details>
<summary>정답</summary>
1. 각 noun에 대해 다른 모든 noun과의 distance 합 계산
2. distance 합이 가장 큰 noun이 outcast
```python
def outcast(self, nouns):
    max_dist = -1
    outcast_noun = None
    for noun in nouns:
        total = sum(self.wn.distance(noun, other) for other in nouns)
        if total > max_dist:
            max_dist = total
            outcast_noun = noun
    return outcast_noun
```
</details>

---

## 핵심 개념 정리

| 개념 | 설명 |
|------|------|
| Synset | 동의어 집합, WordNet의 정점 |
| is-a | 하위어→상위어 관계, WordNet의 간선 |
| DAG | Directed Acyclic Graph, cycle 없는 방향 그래프 |
| SCA | Shortest Common Ancestor, 가장 가까운 공통 조상 |
| SAP | Shortest Ancestral Path, SCA까지의 최단 경로 |
| distance | 두 단어에서 SCA까지 거리의 합 |
| outcast | 집합 내 다른 단어들과 가장 거리가 먼 단어 |
| entity | WordNet의 루트(38003번), 모든 명사의 궁극적 상위어 |
