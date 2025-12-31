# Week 12 - Shortest Path 퀴즈

## Part 1: SP 기초 개념 (pp.1-30)

### Q1. Shortest Path Tree 정의
**SPT(Shortest Path Tree)란?**

<details>
<summary>정답</summary>
출발점 s에서 모든 정점까지의 최단 경로를 모아놓은 트리. 모든 정점이 포함되며, 각 정점까지 최단 거리로 연결됨
</details>

---

### Q2. edgeTo[] 역할
**edgeTo[v]에 저장되는 것은?**

<details>
<summary>정답</summary>
정점 v로 들어오는 간선 (s→...→v 경로에서 v 직전의 간선). SPT에서 v의 부모로 가는 간선
</details>

---

### Q3. distTo[] 역할
**distTo[v]에 저장되는 것은?**

<details>
<summary>정답</summary>
출발점 s에서 정점 v까지의 최단 거리
</details>

---

### Q4. relax 연산
**relax(e) where e = v→w의 동작을 설명하시오.**

<details>
<summary>정답</summary>
만약 distTo[v] + weight(e) < distTo[w]이면:
1. distTo[w] = distTo[v] + weight(e)로 갱신
2. edgeTo[w] = e로 갱신
(더 짧은 경로를 발견하면 업데이트)
</details>

---

### Q5. relax 조건
**언제 relax가 실제로 값을 갱신하나?**

<details>
<summary>정답</summary>
기존 경로보다 더 짧은 경로를 발견했을 때 (distTo[v] + weight(e) < distTo[w])
</details>

---

### Q6. distTo 초기화
**distTo[] 배열의 초기값은?**

<details>
<summary>정답</summary>
- distTo[s] = 0 (출발점)
- distTo[v] = ∞ (나머지 모든 정점)
</details>

---

## Part 2: Bellman-Ford 알고리즘 (pp.31-70)

### Q7. Bellman-Ford 기본 아이디어
**Bellman-Ford 알고리즘의 핵심 아이디어는?**

<details>
<summary>정답</summary>
V-1번 반복하면서 매번 모든 E개의 간선을 relax. V-1번이면 최대 V-1개의 간선을 지나는 모든 경로가 갱신됨
</details>

---

### Q8. Bellman-Ford 반복 횟수
**왜 V-1번 반복하면 충분한가?**

<details>
<summary>정답</summary>
최단 경로는 최대 V-1개의 간선을 가짐 (cycle 없이 V개 정점을 지날 때). 각 반복마다 경로가 최소 1개씩 확정되므로 V-1번이면 모든 경로 완성
</details>

---

### Q9. Bellman-Ford 시간복잡도
**Bellman-Ford의 시간복잡도는?**

<details>
<summary>정답</summary>
O(V × E) - V-1번 반복 × E개 간선 relax
</details>

---

### Q10. Bellman-Ford 장점
**Bellman-Ford가 Dijkstra보다 좋은 점은?**

<details>
<summary>정답</summary>
음수 가중치 간선이 있어도 동작함 (단, 음수 사이클은 안 됨)
</details>

---

### Q11. T/F - Bellman-Ford
1. **Bellman-Ford는 음수 가중치 간선에서도 동작한다.**
2. **Bellman-Ford는 음수 사이클이 있으면 동작하지 않는다.**
3. **Bellman-Ford는 V번 반복해야 한다.**

<details>
<summary>정답</summary>
1. True - 음수 가중치 OK
2. True - 음수 사이클 있으면 최단 경로 정의 불가
3. False - V-1번 반복
</details>

---

### Q12. Bellman-Ford iteration 추적
**8개 정점 그래프에서 Bellman-Ford 1회 iteration 후 distTo[] 변화를 설명하시오.**

<details>
<summary>정답</summary>
1회차: 출발점에서 직접 연결된 정점들의 distTo가 갱신됨
2회차: 2개 간선 거리의 정점들이 갱신됨
3회차 이후: 점점 멀리 있는 정점들이 갱신됨
(구체적 값은 그래프 구조에 따라 다름)
</details>

---

## Part 3: Dijkstra 알고리즘 (pp.61-90)

### Q13. Dijkstra 핵심 아이디어
**Dijkstra 알고리즘의 핵심 아이디어는?**

<details>
<summary>정답</summary>
"모든 방향으로 같은 속도로 탐색" - 가장 가까운 미방문 정점부터 선택하여 relax
</details>

---

### Q14. Dijkstra에서 minPQ 역할
**Dijkstra에서 minPQ는 무엇을 기준으로 정렬하나?**

<details>
<summary>정답</summary>
distTo[] 값 기준 (출발점에서의 현재까지 알려진 최단 거리)
</details>

---

### Q15. IndexMinPQ 구조
**Dijkstra에서 사용하는 IndexMinPQ의 index와 key는?**

<details>
<summary>정답</summary>
- index = 정점 번호 (vertex)
- key = distTo[정점] (해당 정점까지의 거리)
</details>

---

### Q16. Dijkstra 시간복잡도
**Binary Heap 기반 Dijkstra의 시간복잡도는?**

<details>
<summary>정답</summary>
O(E log V) - 각 간선마다 최대 1번 decrease key (log V)
</details>

---

### Q17. Dijkstra 제한 조건
**Dijkstra는 어떤 그래프에서 동작하지 않는가?**

<details>
<summary>정답</summary>
음수 가중치 간선이 있는 그래프. 한 번 방문한 정점은 다시 방문하지 않기 때문에 나중에 음수 간선으로 더 짧은 경로가 발견되어도 갱신 불가
</details>

---

### Q18. T/F - Dijkstra
1. **Dijkstra는 양수 소수점 가중치에서 동작한다.**
2. **Dijkstra는 음수 가중치 간선에서 동작하지 않는다.**
3. **Dijkstra의 시간복잡도는 O(V × E)이다.**

<details>
<summary>정답</summary>
1. True - 양수이기만 하면 됨
2. True - 음수 가중치 불가
3. False - O(E log V) (binary heap 사용 시)
</details>

---

### Q19. Dijkstra 실행 추적
**minPQ에서 정점을 꺼내는 순서가 의미하는 것은?**

<details>
<summary>정답</summary>
출발점에서 가까운 순서대로 정점이 확정됨. 꺼낸 정점의 distTo는 확정된 최단 거리
</details>

---

## Part 4: Acyclic SP (pp.91-120)

### Q20. Acyclic SP 적용 조건
**Acyclic SP는 어떤 그래프에서 사용 가능한가?**

<details>
<summary>정답</summary>
DAG (Directed Acyclic Graph) - 사이클이 없는 방향 그래프
</details>

---

### Q21. Acyclic SP 핵심 아이디어
**Acyclic SP에서 정점을 relax하는 순서는?**

<details>
<summary>정답</summary>
위상 정렬(Topological Order) 순서. v→w 간선이 있으면 v가 w보다 먼저 처리됨
</details>

---

### Q22. 위상 정렬 순서의 장점
**왜 위상 정렬 순서로 relax하면 1번만 처리해도 되나?**

<details>
<summary>정답</summary>
정점 v를 처리할 때 v로 들어오는 모든 간선의 출발점들이 이미 처리 완료됨. 따라서 v까지의 최단 거리가 이미 확정된 상태
</details>

---

### Q23. Acyclic SP 시간복잡도
**Acyclic SP의 시간복잡도는?**

<details>
<summary>정답</summary>
O(E + V) - 위상 정렬 O(E+V) + 각 간선 1번씩 relax O(E)
</details>

---

### Q24. 알고리즘 비교
**Bellman-Ford, Dijkstra, Acyclic SP를 비교하시오.**

<details>
<summary>정답</summary>

| 알고리즘 | 시간복잡도 | 제한 조건 |
|---------|-----------|----------|
| Bellman-Ford | O(V × E) | 음수 사이클 없어야 함 |
| Dijkstra | O(E log V) | 음수 가중치 없어야 함 |
| Acyclic SP | O(E + V) | DAG (사이클 없어야 함) |

</details>

---

### Q25. 알고리즘 선택
**주어진 조건에서 가장 적합한 알고리즘은?**
- DAG + 음수 가중치 있음
- 일반 그래프 + 양수 가중치만
- 일반 그래프 + 음수 가중치 있음

<details>
<summary>정답</summary>
- DAG + 음수 가중치: Acyclic SP (가장 빠름, 음수 OK)
- 일반 그래프 + 양수 가중치: Dijkstra (빠르고 안정적)
- 일반 그래프 + 음수 가중치: Bellman-Ford (유일한 선택)
</details>

---

## Part 5: Seam Carving (pp.110-150)

### Q26. Seam Carving이란?
**Seam Carving의 목적은?**

<details>
<summary>정답</summary>
Content-aware image resizing - 이미지의 중요한 부분을 보존하면서 크기를 줄이는 기법
</details>

---

### Q27. Seam 정의
**Seam(심)이란?**

<details>
<summary>정답</summary>
위에서 아래로 (또는 왼쪽에서 오른쪽으로) 연결된 픽셀들의 경로. 각 행(또는 열)에서 정확히 하나의 픽셀을 선택하며, 인접한 행의 픽셀은 좌우로 최대 1칸 차이
</details>

---

### Q28. Energy(에너지)란?
**픽셀의 energy는 무엇을 의미하나?**

<details>
<summary>정답</summary>
픽셀의 중요도. 주변 픽셀과의 색상 차이(gradient)가 클수록 중요한 경계선이므로 energy가 높음
</details>

---

### Q29. Energy 계산
**energy 계산 공식의 핵심 아이디어는?**

<details>
<summary>정답</summary>
Δx² + Δy² (수평 gradient² + 수직 gradient²)
- Δx = 왼쪽 픽셀과 오른쪽 픽셀의 색상 차이
- Δy = 위 픽셀과 아래 픽셀의 색상 차이
</details>

---

### Q30. Seam Carving과 SP
**Seam Carving에서 어떤 SP 알고리즘을 사용하나?**

<details>
<summary>정답</summary>
Acyclic SP - 이미지는 DAG로 모델링 가능 (위→아래 또는 왼→오른쪽 방향만 존재)
</details>

---

### Q31. 위상 정렬 필요성
**Seam Carving에서 위상 정렬을 따로 계산해야 하나?**

<details>
<summary>정답</summary>
아니오. 행 순서(row order)가 이미 위상 정렬 순서. 위에서 아래로 순서대로 처리하면 됨
</details>

---

### Q32. distTo[][] 구성
**Seam Carving에서 distTo[row][col]은?**

<details>
<summary>정답</summary>
(0,0)에서 (row, col)까지 도달하는 최소 energy 합
</details>

---

### Q33. Seam 찾기
**최소 energy seam을 찾는 방법은?**

<details>
<summary>정답</summary>
1. 마지막 행에서 distTo가 가장 작은 열 찾기
2. edgeTo를 따라 역추적하여 경로 복원
</details>

---

### Q34. findVerticalSeam() 반환값
**findVerticalSeam()이 반환하는 것은?**

<details>
<summary>정답</summary>
int[] 배열 - 각 행에서 선택된 열 번호 (길이 = height)
예: [1, 2, 1, 0] = 0행에서 1열, 1행에서 2열, 2행에서 1열, 3행에서 0열
</details>

---

### Q35. Seam Carving 시간복잡도
**W×H 이미지에서 vertical seam 하나를 찾는 시간복잡도는?**

<details>
<summary>정답</summary>
O(W × H) - 모든 픽셀을 한 번씩 처리. Acyclic SP의 O(E+V)에서 V=W×H, E≈3×W×H
</details>

---

## 핵심 개념 정리

| 개념 | 설명 |
|------|------|
| SPT | Shortest Path Tree, 최단 경로 트리 |
| edgeTo[v] | v로 들어오는 SPT 간선 |
| distTo[v] | s에서 v까지 최단 거리 |
| relax(e) | 더 짧은 경로 발견 시 갱신 |
| Bellman-Ford | V-1번 × E 간선 relax, O(VE), 음수 가중치 OK |
| Dijkstra | minPQ 기반, O(E log V), 양수 가중치만 |
| Acyclic SP | 위상정렬 순 relax, O(E+V), DAG만 |
| Seam Carving | 최소 energy 경로로 이미지 축소 |
| Energy | 픽셀 중요도 (gradient 기반) |
