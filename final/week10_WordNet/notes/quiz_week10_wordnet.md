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
