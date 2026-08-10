# Projects/Labs

작업 루트. 추론은 영어로 하되 **답변은 한국어로** 한다.

여기에는 두 개의 Unity 프로젝트가 나란히 선다.

| 위치 | 정체 | 상태 |
|---|---|---|
| `CarrotLabs/` | 원본. 비공개. 액션 RTS 2단계 진행 중 | 유지 |
| (미정) | 조작감 비교용 **공개 기반 저장소** | 아직 없음 |

## 위키

루트 문서는 `Wiki/`에 있다. 구조·스타일·편집기는 `CarrotLabs/Wiki/`와 같은 것을 쓴다.

- `Wiki/index.html` — 문서 목록. **세션 시작 시 여기부터 읽는다.**
- `Wiki/Plan.html` — 「조작감 비교 기반 프로젝트 분리 계획」. 무엇을 왜 그 순서로 할지는 전부 거기에 있다.
- 브라우저에서 고치려면 `Wiki/wiki.cmd` 실행 → `http://127.0.0.1:8765/index.html`.
  `file://`로 열면 편집 버튼이 뜨지 않는다(브라우저가 파일에 쓸 방법이 없어서).
- 문서를 새로 만들면 `wiki.css` + `wiki-edit.js`를 걸고 `index.html`에 카드를 추가한다.

### 공개 Pages — 한시적

<https://ovfl-house.github.io/labs-wiki/> (repo `ovfl-house/labs-wiki`, **public**).
`main`에 push하면 1~2분 뒤 반영된다.

- **이 저장소는 공개다.** `.gitignore`가 허용 목록 방식인 이유가 그것이다 —
  옆의 `CarrotLabs`에는 구매 에셋이 728MB 있고, 한 번 딸려가면 되돌릴 수 없다.
  **`git add -f`를 쓰지 말 것.** 올릴 것이 생기면 `.gitignore`에 한 줄을 더한다.
- `Wiki/index.html`의 `../CarrotLabs/...` 링크는 **웹에서 404다.** 로컬 전용이고, 그래야 맞다.
- **분리 계획이 끝나면 이 Pages는 내린다.** 목적이 「계획이 굴러가는 동안 폰에서 읽는 것」뿐이라
  끝난 뒤에도 공개로 두면 이유 없이 노출만 남는다.

**이 위키가 다루는 것은 「옆에 새 프로젝트를 세우는 일」뿐이다.**
CarrotLabs 내부의 기획·구현 문서는 그 프로젝트 자신의 `Wiki/`가 소유한다. 여기로 옮겨오지 않는다.

## CarrotLabs 를 건드릴 때

`CarrotLabs/CLAUDE.md`가 그 프로젝트의 규약이다. **반드시 먼저 읽는다.**
분리 작업은 원본을 건드리지 않는다 — 원본은 액션 RTS를 그대로 계속한다.

## 공개 저장소를 만들 때

`Wiki/Plan.html` 4장 순서를 따른다. 그 전에 답이 필요한 것:

- **0단계: 저장소 이름이 아직 안 정해졌다.** 후보 `ControlFeelLab` · `SchemeLab` · `control-feel-lab`.
  정해지기 전에 임의로 만들지 말 것.

공개 전 필수 (`Wiki/Plan.html` 3장) — 하나라도 남으면 라이선스 위반이 공개된 채로 박제된다:

1. 구매 에셋(Layer Lab, Lana Studio, CelerisLab, OccaSoftware, DOTween) **0개**
2. `Packages/manifest.json`의 로컬 패키지 `com.ovfl.utilities` 제거
3. 캐릭터는 캡슐/사각형 도형으로 새로 만든다 (비교에는 그림이 방해다)
4. 히스토리 세탁은 **하지 않는다.** 새로 파고 필요한 것만 옮긴다.

## 원본과의 방향

조작 스크립트가 갈라지면 **공개 저장소가 원본**, `CarrotLabs`가 복사본이다.
개선은 항상 **공개 → 비공개** 방향으로만 흐른다. 반대로 하면 옮길 때마다 다시 세탁해야 한다.
