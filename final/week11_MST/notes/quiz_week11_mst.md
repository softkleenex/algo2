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
