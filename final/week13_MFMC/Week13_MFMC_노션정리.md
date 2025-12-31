# Week 13: Max-Flow Min-Cut

> Ford-Fulkerson, FlowEdge, FlowNetwork, Augmenting Path, Baseball Elimination

---

## 📚 목차
1. [핵심 개념](#핵심-개념)
2. [알고리즘](#알고리즘)
3. [코드 구현](#코드-구현)
4. [퀴즈 문제](#퀴즈-문제)

---


## 핵심 개념 & 퀴즈

# Week 13: Max-Flow Min-Cut (MFMC) 시험 대비 자료

## 목차
1. [핵심 개념](#핵심-개념)
2. [FlowEdge 클래스](#flowedge-클래스)
3. [FlowNetwork 클래스](#flownetwork-클래스)
4. [Ford-Fulkerson 알고리즘](#ford-fulkerson-알고리즘)
5. [Baseball Elimination](#baseball-elimination)
6. [퀴즈 문제 (시험 필수)](#퀴즈-문제-시험-필수)

---

## 핵심 개념

### 1. Max-Flow Min-Cut 정리

**Max-Flow Min-Cut Theorem**
- 네트워크에서 출발지(source)에서 도착지(sink)로 흐를 수 있는 최대 유량(max flow)은 출발지와 도착지를 분리하는 최소 컷(min cut)의 용량과 같다.
- **Max Flow = Min Cut**

**주요 용어**
- **Capacity (용량)**: 간선이 허용할 수 있는 최대 유량
- **Flow (유량)**: 간선에 실제로 흐르는 유량 (항상 0 ≤ flow ≤ capacity)
- **Residual Capacity (잔여 용량)**: 간선에 추가로 흐를 수 있는 유량
- **Cut (컷)**: 네트워크를 출발지 그룹과 도착지 그룹으로 나누는 간선들의 집합

### 2. Residual Graph (잔여 그래프)

현재 유량 배정 상태에서 추가로 유량을 흘릴 수 있는 경로를 찾기 위한 그래프

**두 가지 종류의 간선**
1. **Forward Edge (전방 간선)**: 원래 방향으로 잔여 용량이 남아있는 간선
   - Remaining capacity = capacity - flow
   - flow를 증가시킬 수 있음

2. **Backward Edge (후방 간선)**: 반대 방향으로 이미 배정된 유량을 감소시킬 수 있는 간선
   - Remaining capacity = flow
   - flow를 감소시킬 수 있음

### 3. Augmenting Path (증가 경로)

출발지에서 도착지까지 잔여 용량이 양수인 경로
- **Forward 간선**: remaining capacity > 0
- **Backward 간선**: flow > 0 (이미 배정된 유량을 되돌릴 수 있음)

**Bottleneck Capacity (병목 용량) = minflow**
- Augmenting path 상의 모든 간선의 잔여 용량 중 **최소값**
- 이 경로를 통해 추가로 흘릴 수 있는 최대 유량

---

## FlowEdge 클래스

### 클래스 구조

```python
class FlowEdge:
    def __init__(self, v, w, capacity):
        self.v = v           # 출발 정점
        self.w = w           # 도착 정점
        self.capacity = capacity  # 최대 용량
        self.flow = 0.0      # 현재 유량 (초기값 0)
```

### 주요 메서드

#### 1. `other(vertex)`
주어진 정점의 반대편 정점을 반환

```python
e = FlowEdge(2, 3, 10)
print(e.other(2))  # 3
print(e.other(3))  # 2
```

#### 2. `remainingCapacityTo(vertex)` ⭐️⭐️⭐️

주어진 정점 방향으로의 **잔여 용량**을 반환

```python
e = FlowEdge(3, 4, 90)
e.flow = 30

# Forward 방향 (3 → 4)
print(e.remainingCapacityTo(4))  # 60.0 (capacity - flow = 90 - 30)

# Backward 방향 (4 → 3)
print(e.remainingCapacityTo(3))  # 30.0 (flow = 30)
```

**구현 로직**
```python
def remainingCapacityTo(self, vertex):
    if vertex == self.v:      # Backward 방향 (역방향)
        return self.flow      # 취소 가능한 유량
    elif vertex == self.w:    # Forward 방향 (순방향)
        return self.capacity - self.flow  # 추가 가능한 유량
    else:
        self.invalidIndex(vertex)
```

**핵심 포인트**
- `vertex == self.v` (backward): 반환값 = `flow` (이미 배정된 유량을 되돌릴 수 있음)
- `vertex == self.w` (forward): 반환값 = `capacity - flow` (추가로 보낼 수 있는 유량)

#### 3. `addRemainingFlowTo(vertex, delta)` ⭐️⭐️⭐️

주어진 정점 방향으로 delta만큼의 유량을 추가

```python
e = FlowEdge(2, 3, 10)

# Forward 방향으로 5 추가
e.addRemainingFlowTo(3, 5)
print(e.flow)  # 5.0

# Backward 방향으로 4 추가 (실제로는 flow 감소)
e.addRemainingFlowTo(2, 4)
print(e.flow)  # 1.0
```

**구현 로직**
```python
def addRemainingFlowTo(self, vertex, delta):
    if vertex == self.v:      # Backward 방향: flow 감소
        self.flow -= delta
    elif vertex == self.w:    # Forward 방향: flow 증가
        self.flow += delta
    else:
        self.invalidIndex(vertex)
```

**핵심 포인트**
- `vertex == self.v` (backward): `flow -= delta` (유량 취소/감소)
- `vertex == self.w` (forward): `flow += delta` (유량 추가/증가)

### 문자열 표현

```python
def __str__(self):
    return f"{self.v}->{self.w} ({self.flow}/{self.capacity})"

e = FlowEdge(2, 3, 10)
e.flow = 5
print(e)  # 2->3 (5.0/10)
```

### Forward vs Backward 간선 완벽 이해

```python
# 예시: 간선 2→3, capacity=10, 현재 flow=6
e = FlowEdge(2, 3, 10)
e.flow = 6

# Forward 방향 (2 → 3)
e.remainingCapacityTo(3)    # 10 - 6 = 4 (추가로 보낼 수 있는 유량)
e.addRemainingFlowTo(3, 2)  # flow = 6 + 2 = 8 (유량 증가)

# Backward 방향 (3 → 2)
e.remainingCapacityTo(2)    # 6 (현재 flow, 취소 가능한 양)
e.addRemainingFlowTo(2, 3)  # flow = 6 - 3 = 3 (유량 감소/취소)
```

---

## FlowNetwork 클래스

### 클래스 구조

```python
class FlowNetwork:
    def __init__(self, V):
        self.V = V                          # 정점 개수
        self.E = 0                          # 간선 개수
        self.adj = [[] for _ in range(V)]   # 인접 리스트
        self.edges = []                     # 모든 간선 리스트
```

### 중요 특징: adj[] 리스트 ⭐️⭐️⭐️

**Forward와 Backward 간선을 모두 저장**

```python
def addEdge(self, e):
    self.adj[e.v].append(e)  # Forward 간선 (v → w)
    self.adj[e.w].append(e)  # Backward 간선 (w → v)
    self.edges.append(e)
    self.E += 1
```

**핵심**: 하나의 FlowEdge 객체가 adj[]에 **두 번** 추가됨
- `adj[e.v]`에 추가: v에서 w로 가는 forward 간선으로 사용
- `adj[e.w]`에 추가: w에서 v로 가는 backward 간선으로 사용

**예시**
```python
g = FlowNetwork(6)
g.addEdge(FlowEdge(0, 2, 5))
g.addEdge(FlowEdge(1, 2, 4))
g.addEdge(FlowEdge(2, 3, 4))
g.addEdge(FlowEdge(2, 5, 8))
g.addEdge(FlowEdge(6, 2, 6))

# adj[2]에는 2번 정점과 연결된 모든 간선이 포함됨
print(g.adj[2])
# [0->2 (0.0/5.0),    # 0에서 2로 들어오는 간선 (backward로도 사용 가능)
#  1->2 (0.0/4.0),    # 1에서 2로 들어오는 간선 (backward로도 사용 가능)
#  2->3 (0.0/4.0),    # 2에서 3으로 나가는 간선 (forward로 사용)
#  2->5 (0.0/8.0),    # 2에서 5로 나가는 간선 (forward로 사용)
#  6->2 (0.0/6.0)]    # 6에서 2로 들어오는 간선 (backward로도 사용 가능)
```

**왜 이렇게 설계했나?**
- BFS/DFS로 경로를 찾을 때, 각 정점에서 **양방향**으로 갈 수 있는 모든 간선을 쉽게 탐색하기 위함
- `e.other(v)`와 `e.remainingCapacityTo(w)`를 사용하면 forward/backward를 자동으로 처리

### 파일에서 읽기

```python
@staticmethod
def fromFile(fileName):
    # 파일 형식:
    # 첫 줄: 정점 개수
    # 이후: v w capacity (각 간선 정보)

    # 예시 파일 (flownet4.txt):
    # 4
    # 0 1 100
    # 0 2 100
    # 1 3 100
    # 2 3 100

    g = FlowNetwork.fromFile("flownet4.txt")
```

---

## Ford-Fulkerson 알고리즘

### 알고리즘 개요

1. 모든 간선의 flow를 0으로 초기화
2. Residual graph에서 augmenting path를 찾음 (BFS 사용)
3. Augmenting path가 존재하는 동안:
   - 경로의 bottleneck capacity (minflow) 계산
   - 경로의 모든 간선에 minflow만큼 유량 추가
   - Total flow에 minflow 추가
4. 더 이상 augmenting path가 없으면 종료

### 구현

```python
class FordFulkerson:
    def __init__(self, g, s, t):
        self.g = g.copy()  # 원본 그래프 보존
        self.s, self.t = s, t
        self.flow = 0.0

        # Augmenting path가 존재하는 동안 반복
        while self.hasAugmentingPath():
            # 1. Bottleneck capacity 계산
            minflow = float('inf')
            v = t
            while v != s:
                minflow = min(minflow, self.edgeTo[v].remainingCapacityTo(v))
                v = self.edgeTo[v].other(v)

            # 2. 경로에 유량 추가
            v = t
            while v != s:
                self.edgeTo[v].addRemainingFlowTo(v, minflow)
                v = self.edgeTo[v].other(v)

            # 3. Total flow 증가
            self.flow += minflow
```

### BFS로 Augmenting Path 찾기 ⭐️⭐️⭐️

```python
def hasAugmentingPath(self):
    self.edgeTo = [None] * self.g.V
    self.visited = [False] * self.g.V

    q = deque()
    q.append(self.s)
    self.visited[self.s] = True

    while len(q) > 0:
        v = q.popleft()
        for e in self.g.adj[v]:
            w = e.other(v)
            # 핵심: 잔여 용량이 있고 아직 방문하지 않은 정점만 탐색
            if e.remainingCapacityTo(w) > 0 and not self.visited[w]:
                self.edgeTo[w] = e
                self.visited[w] = True
                q.append(w)

    return self.visited[self.t]  # t에 도달 가능한가?
```

**핵심 로직**
- `e.remainingCapacityTo(w) > 0`: forward든 backward든 잔여 용량이 있는 간선만 사용
- `edgeTo[w] = e`: w에 도달하는 데 사용한 간선 저장
- 마지막에 `visited[t]`를 확인하여 augmenting path 존재 여부 반환

### Min-Cut 찾기

```python
def inCut(self, vertex):
    # 마지막 BFS에서 s로부터 도달 가능한 정점들이 min-cut의 source 측
    return self.visited[vertex]
```

**사용 예시**
```python
g8 = FlowNetwork.fromFile("flownet8.txt")
ff8 = FordFulkerson(g8, 0, 7)

print("Max flow:", ff8.flow)  # 28.0

print("Min-cut vertices (source 측):", end=' ')
for v in range(g8.V):
    if ff8.inCut(v):
        print(v, end=' ')  # 0 2 3 6
print()
```

---

## Baseball Elimination

### 문제 정의

야구 리그에서 특정 팀이 우승 가능성이 있는지 판단하는 문제

**팀 x가 탈락하는 조건**
1. **Trivial Elimination**: 다른 팀의 현재 승수가 x의 최대 가능 승수보다 큼
2. **Non-trivial Elimination**: Max-flow 문제로 해결

### Max-Flow 모델링

팀 x의 탈락 여부를 확인하기 위한 그래프 구성:

**정점**
- Source (s): 출발지
- Game nodes: 남은 경기들 (팀 i vs 팀 j)
- Team nodes: x를 제외한 각 팀
- Sink (t): 도착지

**간선**
1. **s → game node**: capacity = 남은 경기 수 `against[i][j]`
2. **game node → team nodes**: capacity = ∞ (어느 팀이 이겨도 상관없음)
3. **team node → t**: capacity = `(x의 최대 가능 승수 - 해당 팀의 현재 승수)`

**탈락 판단**
- Max flow < 총 남은 경기 수 → 팀 x는 탈락
- Max flow = 총 남은 경기 수 → 팀 x는 아직 우승 가능

### 구현 핵심 코드

```python
def isEliminated(self, teamName):
    x = self.team2id[teamName]
    n = self.numberOfTeams
    maxPossibleWins = self.wins[x] + self.remaining[x]

    # 1. Trivial elimination 체크
    trivialEliminators = []
    for i in range(n):
        if i != x and self.wins[i] > maxPossibleWins:
            trivialEliminators.append(self.teams[i])

    if trivialEliminators:
        return True, trivialEliminators

    # 2. 다른 팀들과 남은 경기 구성
    otherTeams = [i for i in range(n) if i != x]
    numOtherTeams = len(otherTeams)

    games = []
    for i in range(numOtherTeams):
        for j in range(i + 1, numOtherTeams):
            teamI = otherTeams[i]
            teamJ = otherTeams[j]
            if self.against[teamI][teamJ] > 0:
                games.append((teamI, teamJ))

    numGames = len(games)

    # 3. 정점 번호 할당
    s = 0
    t = 1 + numGames + numOtherTeams

    teamToNode = {}
    for idx, teamId in enumerate(otherTeams):
        teamToNode[teamId] = 1 + numGames + idx

    # 4. FlowNetwork 구성
    g = FlowNetwork(t + 1)
    totalGameCapacity = 0

    # s → game nodes
    for gameIdx, (teamI, teamJ) in enumerate(games):
        gameNode = 1 + gameIdx
        gameCapacity = self.against[teamI][teamJ]
        totalGameCapacity += gameCapacity
        g.addEdge(FlowEdge(s, gameNode, gameCapacity))
        g.addEdge(FlowEdge(gameNode, teamToNode[teamI], float('inf')))
        g.addEdge(FlowEdge(gameNode, teamToNode[teamJ], float('inf')))

    # team nodes → t
    for teamId in otherTeams:
        capacity = maxPossibleWins - self.wins[teamId]
        if capacity < 0:
            capacity = 0
        g.addEdge(FlowEdge(teamToNode[teamId], t, capacity))

    # 5. Max-flow 계산
    ff = FordFulkerson(g, s, t)

    # 6. 탈락 판단
    if ff.flow < totalGameCapacity:
        teamsResponsible = []
        for teamId in otherTeams:
            if ff.inCut(teamToNode[teamId]):
                teamsResponsible.append(self.teams[teamId])
        return True, teamsResponsible
    else:
        return False, []
```

**핵심 아이디어**
- 모든 남은 경기를 source에서 발생시킴
- 각 경기의 승자를 해당 팀에게 할당
- 각 팀이 받을 수 있는 최대 승수를 sink로의 capacity로 제한
- Max flow가 총 경기 수보다 작으면 → 어떤 팀이든 x보다 많이 이기게 됨 → x 탈락

---

## 퀴즈 문제 (시험 필수)

### 문제 1: Max Flow 검증 ⭐️⭐️

다음 그래프에서 출발지(정점 0)에서 도착지(정점 5)로 흐르는 flow의 합이 4인 해가 올바른 max flow인가?

**그래프 정보**:
```
0 → 1: flow=2, capacity=3
0 → 2: flow=2, capacity=3
1 → 3: flow=2, capacity=2
2 → 4: flow=2, capacity=2
3 → 5: flow=2, capacity=4
4 → 5: flow=2, capacity=4
```

**정답**: **올바름**

**해설**:
1. **Flow conservation 확인** (출발지/도착지 제외한 모든 정점):
   - 정점 1: 들어옴 2, 나감 2 ✓
   - 정점 2: 들어옴 2, 나감 2 ✓
   - 정점 3: 들어옴 2, 나감 2 ✓
   - 정점 4: 들어옴 2, 나감 2 ✓

2. **Capacity constraint 확인** (모든 간선):
   - 0→1: 2 ≤ 3 ✓
   - 0→2: 2 ≤ 3 ✓
   - 1→3: 2 ≤ 2 ✓
   - 2→4: 2 ≤ 2 ✓
   - 3→5: 2 ≤ 4 ✓
   - 4→5: 2 ≤ 4 ✓

3. **Total flow 확인**:
   - 출발지(0)에서 나가는 flow: 2 + 2 = 4
   - 도착지(5)로 들어오는 flow: 2 + 2 = 4 ✓

4. **Max flow 검증**:
   - 이 그래프의 min-cut을 찾으면 용량이 4임을 알 수 있음
   - 예: S = {0, 1, 2}, T = {3, 4, 5}
   - Cut 용량 = c(1,3) + c(2,4) = 2 + 2 = 4
   - Max flow = Min cut = 4 ✓

**결론**: 이 flow 배정은 올바른 max flow입니다.

---

### 문제 2: Augmenting Path의 minflow ⭐️⭐️⭐️

다음 경로에서 추가로 흘릴 수 있는 최대 유량(minflow)은?

**하이라이트한 경로**: 0 → 1 → 3 ← 4 → 5

**각 간선 정보**:
- 0 → 1: flow=0, capacity=10
- 1 → 3: flow=0, capacity=4
- **4 → 3**: flow=3, capacity=5 (backward로 사용)
- 4 → 5: flow=3, capacity=5

**정답**: **minflow = 2**

**해설**:

경로를 따라가며 각 간선의 잔여 용량을 계산:

1. **Forward 0 → 1**:
   ```python
   e = FlowEdge(0, 1, 10)
   e.flow = 0
   e.remainingCapacityTo(1) = 10 - 0 = 10
   ```

2. **Forward 1 → 3**:
   ```python
   e = FlowEdge(1, 3, 4)
   e.flow = 0
   e.remainingCapacityTo(3) = 4 - 0 = 4
   ```

3. **Backward 4 → 3** (핵심!):
   ```python
   # 원래 간선은 4 → 3이고, 현재 flow=3
   e = FlowEdge(4, 3, 5)
   e.flow = 3
   # 3에서 4로 backward로 사용할 때의 잔여 용량
   e.remainingCapacityTo(3) = flow = 3
   ```
   - **핵심**: Backward 간선의 잔여 용량은 현재 flow!
   - 이미 배정된 유량 3을 되돌릴 수 있음

4. **Forward 4 → 5**:
   ```python
   e = FlowEdge(4, 5, 5)
   e.flow = 3
   e.remainingCapacityTo(5) = 5 - 3 = 2
   ```

**Minflow 계산**:
```
minflow = min(10, 4, 3, 2) = 2
```

**결론**: 이 경로를 통해 최대 2만큼의 유량을 추가로 흘릴 수 있습니다.

---

### 문제 3: FlowEdge 클래스 ⭐️⭐️⭐️

다음 코드의 출력은?

```python
e1 = FlowEdge(2, 3, 10)
e1.addRemainingFlowTo(3, 5)  # forward로 flow 5 추가
e1.addRemainingFlowTo(2, 4)  # backward로 flow 4 감소
print(e1.remainingCapacityTo(3), e1.remainingCapacityTo(2))
```

**정답**: `9.0 1.0`

**해설**:

단계별 실행:

1. **초기 상태**:
   ```python
   e1 = FlowEdge(2, 3, 10)
   # v=2, w=3, capacity=10, flow=0
   ```

2. **Forward로 5 추가**:
   ```python
   e1.addRemainingFlowTo(3, 5)
   # vertex(3) == e1.w이므로 forward 방향
   # self.flow += delta
   # flow = 0 + 5 = 5
   ```

3. **Backward로 4 추가 (실제로는 감소)**:
   ```python
   e1.addRemainingFlowTo(2, 4)
   # vertex(2) == e1.v이므로 backward 방향
   # self.flow -= delta
   # flow = 5 - 4 = 1
   ```

4. **최종 잔여 용량 계산**:
   ```python
   # Forward 방향 (2 → 3)
   e1.remainingCapacityTo(3)
   # vertex(3) == e1.w
   # return self.capacity - self.flow
   # = 10 - 1 = 9.0

   # Backward 방향 (3 → 2)
   e1.remainingCapacityTo(2)
   # vertex(2) == e1.v
   # return self.flow
   # = 1.0
   ```

**핵심 개념**:
- Forward로 유량을 추가하면 `flow` 증가
- Backward로 유량을 추가하면 `flow` 감소 (취소)
- Forward 잔여 용량 = `capacity - flow`
- Backward 잔여 용량 = `flow`

---

### 문제 4: FlowNetwork adj[] ⭐️⭐️⭐️

다음 코드의 출력은?

```python
# flownet8.txt 내용:
# 8
# 0 1 10
# 0 2 5
# 0 3 15
# 1 2 4
# 1 4 9
# 1 5 15
# 2 3 4
# 2 5 8
# 3 6 16
# 4 7 10
# 5 4 15
# 5 7 10
# 6 2 6
# 6 7 10

g8 = FlowNetwork.fromFile("flownet8.txt")
print(g8.adj[2])
```

**정답**:
```
[0->2 (0.0/5.0), 1->2 (0.0/4.0), 2->3 (0.0/4.0), 2->5 (0.0/8.0), 6->2 (0.0/6.0)]
```

**해설**:

`adj[2]`에는 정점 2에 인접한 **모든 간선**이 포함됩니다:

1. **들어오는 간선 (backward로 사용 가능)**:
   - `0->2 (0.0/5.0)`: 0에서 2로 들어오는 간선
   - `1->2 (0.0/4.0)`: 1에서 2로 들어오는 간선
   - `6->2 (0.0/6.0)`: 6에서 2로 들어오는 간선

2. **나가는 간선 (forward로 사용 가능)**:
   - `2->3 (0.0/4.0)`: 2에서 3으로 나가는 간선
   - `2->5 (0.0/8.0)`: 2에서 5로 나가는 간선

**FlowNetwork.addEdge() 동작 방식**:
```python
def addEdge(self, e):
    self.adj[e.v].append(e)  # v에서 출발하는 간선 추가
    self.adj[e.w].append(e)  # w에도 추가 (backward 사용 위해)
    self.edges.append(e)
    self.E += 1
```

예를 들어, `FlowEdge(0, 2, 5)`를 추가하면:
- `adj[0]`에 추가됨 (0→2 forward로 사용)
- `adj[2]`에도 추가됨 (2→0 backward로 사용)

**핵심 포인트**:
- adj[v]에는 v에 인접한 forward 간선뿐 아니라 backward 간선도 포함
- 같은 FlowEdge 객체가 두 정점의 adj[]에 모두 추가됨
- BFS에서 `e.other(v)`와 `e.remainingCapacityTo(w)`를 사용하면 자동으로 forward/backward 처리됨

---

### 문제 5: Augmenting Path 찾기 ⭐️⭐️⭐️

다음 그래프에서 augmenting path와 minflow를 구하시오.

**그래프 정보**:
```
0 → 2: flow=0, capacity=4
2 → 4: flow=0, capacity=4
1 → 4: flow=2, capacity=2 (이미 full!)
1 → 3: flow=0, capacity=3
3 → 5: flow=0, capacity=3
```

**경로**: 0 → 2 → 4 ← 1 → 3 → 5

**정답**:
- **Path**: `0 2 4 1 3 5`
- **minflow = 2**

**해설**:

경로를 따라가며 각 간선의 잔여 용량을 계산:

1. **Forward 0 → 2**:
   ```python
   e = FlowEdge(0, 2, 4)
   e.flow = 0
   e.remainingCapacityTo(2) = 4 - 0 = 4
   ```

2. **Forward 2 → 4**:
   ```python
   e = FlowEdge(2, 4, 4)
   e.flow = 0
   e.remainingCapacityTo(4) = 4 - 0 = 4
   ```

3. **Backward 1 → 4** (핵심!):
   ```python
   # 원래 간선은 1 → 4이고, 이미 full (flow=2, capacity=2)
   e = FlowEdge(1, 4, 2)
   e.flow = 2
   # 4에서 1로 backward로 사용할 때의 잔여 용량
   e.remainingCapacityTo(4) = flow = 2
   ```
   - 1→4 간선은 이미 포화 상태 (flow=capacity=2)
   - 하지만 역방향(4→1)으로 사용하여 이미 배정된 유량 2를 되돌릴 수 있음!

4. **Forward 1 → 3**:
   ```python
   e = FlowEdge(1, 3, 3)
   e.flow = 0
   e.remainingCapacityTo(3) = 3 - 0 = 3
   ```

5. **Forward 3 → 5**:
   ```python
   e = FlowEdge(3, 5, 3)
   e.flow = 0
   e.remainingCapacityTo(5) = 3 - 0 = 3
   ```

**Minflow 계산**:
```
minflow = min(4, 4, 2, 3, 3) = 2
```

**유량 추가 후 변화**:
이 경로를 통해 2만큼 유량을 추가하면:
- 0→2: flow 0 → 2
- 2→4: flow 0 → 2
- **1→4: flow 2 → 0** (backward로 2 감소)
- 1→3: flow 0 → 2
- 3→5: flow 0 → 2

**핵심 개념**:
- Backward 간선을 사용하면 잘못된 경로 선택을 되돌릴 수 있음
- 병목(bottleneck)은 backward 간선의 현재 flow가 될 수 있음
- 이 경로를 통해 max flow를 증가시킬 수 있음

---

## 추가 연습 문제

### 연습 1: Flow Conservation

다음 중 올바른 flow 배정은?

```
정점 2에 대해:
들어오는 간선: 0→2 (flow=3), 1→2 (flow=2)
나가는 간선: 2→3 (flow=4), 2→4 (flow=1)
```

**정답**: 올바름

**이유**:
- 들어오는 flow 합 = 3 + 2 = 5
- 나가는 flow 합 = 4 + 1 = 5
- Flow conservation 만족 ✓

---

### 연습 2: Residual Capacity

간선 e: 5 → 7, capacity=10, flow=6

다음을 계산하시오:
1. `e.remainingCapacityTo(7)` = ?
2. `e.remainingCapacityTo(5)` = ?

**정답**:
1. `e.remainingCapacityTo(7)` = 10 - 6 = **4** (forward 방향)
2. `e.remainingCapacityTo(5)` = 6 = **6** (backward 방향)

---

### 연습 3: Max-Flow 계산

다음 간단한 그래프의 max flow를 구하시오:

```
s(0) → 1: capacity=5
s(0) → 2: capacity=3
1 → t(3): capacity=4
2 → t(3): capacity=6
```

**정답**: max flow = **7**

**이유**:
- 경로 0→1→3: 최대 min(5, 4) = 4
- 경로 0→2→3: 최대 min(3, 6) = 3
- Total: 4 + 3 = 7

하지만 더 정확히는:
- Min cut: S = {0, 1}, T = {2, 3}
- Cut 용량 = c(0,2) + c(1,3) = 3 + 4 = 7
- 또는 S = {0, 2}, T = {1, 3}
- Cut 용량 = c(0,1) + c(2,3) = 5 + 6 = 11 (이건 min cut이 아님)

실제로는 첫 번째가 min cut이므로 max flow = 7

---

## 시험 대비 체크리스트

### 이론
- [ ] Max-Flow Min-Cut 정리 이해
- [ ] Residual graph와 augmenting path 개념
- [ ] Forward/Backward 간선의 차이
- [ ] Flow conservation 법칙
- [ ] Ford-Fulkerson 알고리즘의 동작 원리

### 구현
- [ ] FlowEdge 클래스의 주요 메서드
  - [ ] `remainingCapacityTo()`: forward vs backward
  - [ ] `addRemainingFlowTo()`: flow 증가/감소
  - [ ] `other()`: 반대편 정점 반환
- [ ] FlowNetwork의 adj[] 구조
  - [ ] Forward와 backward 간선 모두 포함
  - [ ] 같은 FlowEdge가 두 번 추가됨
- [ ] BFS로 augmenting path 찾기
- [ ] Minflow (bottleneck capacity) 계산

### 응용
- [ ] Baseball Elimination 문제 모델링
- [ ] Trivial vs Non-trivial elimination
- [ ] Max-flow 그래프 구성 방법
- [ ] Min-cut으로 탈락 원인 팀 찾기

---

## 핵심 코드 스니펫

### FlowEdge 사용 예시

```python
# 간선 생성
e = FlowEdge(2, 3, 10)

# Forward 방향으로 유량 추가
print(e.remainingCapacityTo(3))  # 10.0 (capacity - flow)
e.addRemainingFlowTo(3, 5)       # flow += 5
print(e.flow)                     # 5.0
print(e.remainingCapacityTo(3))  # 5.0
print(e.remainingCapacityTo(2))  # 5.0 (현재 flow)

# Backward 방향으로 유량 감소
e.addRemainingFlowTo(2, 2)       # flow -= 2
print(e.flow)                     # 3.0
print(e.remainingCapacityTo(3))  # 7.0 (capacity - flow)
print(e.remainingCapacityTo(2))  # 3.0 (현재 flow)
```

### Augmenting Path 탐색

```python
def hasAugmentingPath(self):
    self.edgeTo = [None] * self.g.V
    self.visited = [False] * self.g.V

    q = deque()
    q.append(self.s)
    self.visited[self.s] = True

    while len(q) > 0:
        v = q.popleft()
        for e in self.g.adj[v]:
            w = e.other(v)
            # 핵심: 잔여 용량이 있는 간선만 사용
            if e.remainingCapacityTo(w) > 0 and not self.visited[w]:
                self.edgeTo[w] = e
                self.visited[w] = True
                q.append(w)

    return self.visited[self.t]
```

### Minflow 계산 및 유량 추가

```python
# Bottleneck capacity 계산
minflow = float('inf')
v = t
while v != s:
    minflow = min(minflow, self.edgeTo[v].remainingCapacityTo(v))
    v = self.edgeTo[v].other(v)

# 경로에 유량 추가
v = t
while v != s:
    self.edgeTo[v].addRemainingFlowTo(v, minflow)
    v = self.edgeTo[v].other(v)

# Total flow 증가
self.flow += minflow
```

---

## 핵심 공식 요약

### Flow Network
```
0 ≤ f(u, v) ≤ c(u, v)                    (용량 제약)
Σ f(u, v) = Σ f(v, w)  (∀v ≠ s, t)     (유량 보존)
|f| = Σ f(s, v) = Σ f(u, t)             (유량 값)
```

### Cut
```
c(S, T) = Σ c(u, v)  (u ∈ S, v ∈ T)    (Cut 용량)
|f| ≤ c(S, T)  (모든 Cut에 대해)         (약한 쌍대성)
max |f| = min c(S, T)                    (Max-Flow Min-Cut)
```

### Residual Capacity
```
cf(u, v) = c(u, v) - f(u, v)  (순방향/forward)
cf(v, u) = f(u, v)            (역방향/backward)
```

### Baseball Elimination
```
maxWins[x] = wins[x] + remaining[x]

Trivial: wins[i] > maxWins[x]

Flow Network:
- s → game(i,j): against[i][j]
- game(i,j) → team(i): ∞
- team(i) → t: maxWins[x] - wins[i]

탈락 ⟺ maxFlow < Σ against[i][j]
```

---

## 마무리

**시험에서 주의할 점**:
1. **Forward와 Backward 간선을 명확히 구분**할 것
2. `remainingCapacityTo()`의 **방향에 따라 계산이 다름**
   - Forward (v→w): `capacity - flow`
   - Backward (w→v): `flow`
3. FlowNetwork의 `adj[]`에는 **양방향 간선이 모두 포함**됨
4. Augmenting path를 찾을 때 **잔여 용량 > 0인 간선만 사용**
5. Minflow는 경로상 모든 간선의 잔여 용량 중 **최소값**
6. Backward 간선은 **유량 취소**를 의미함

**자주 나오는 실수**:
- ❌ Backward 간선의 잔여 용량 = `capacity - flow` (틀림!)
- ✅ Backward 간선의 잔여 용량 = `flow` (맞음!)
- ❌ `addRemainingFlowTo(v, delta)`에서 항상 flow 증가 (틀림!)
- ✅ Forward면 증가, Backward면 감소 (맞음!)
- ❌ Baseball Elimination에서 모든 팀 포함 (틀림!)
- ✅ 탐락 여부를 확인하는 팀 x는 제외 (맞음!)
- ❌ Min-cut은 임의로 정함 (틀림!)
- ✅ 마지막 BFS의 visited[] 배열로 결정 (맞음!)

**꼭 기억할 핵심**:
1. **Max Flow = Min Cut**
2. **Backward 간선 = 유량 취소**
3. **adj[]에는 forward + backward 모두**
4. **Minflow = 경로상 잔여 용량의 최소값**
5. **Baseball Elimination = 게임 → 팀 → Sink**

Good luck! 🍀
