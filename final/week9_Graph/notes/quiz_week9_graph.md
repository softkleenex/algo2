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

