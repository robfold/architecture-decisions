# Architecture Decisions

맥락, 대안의 손익, 결과, 재검토 조건을 보존하는 짧고 근거에 기반한 아키텍처 결정 기록을 작성합니다.

Architecture Decisions는 ADR을 쓰기 전에 **이 선택이 정말 ADR을 필요로 하는지**부터 판단하는 작성 컨벤션이자 Codex skill입니다. Michael Nygard의 경량 기록, ISO 42010의 rationale, MADR의 대안 비교, ATAM-lite 위험 점검을 결합하되 무거운 아키텍처 프로세스를 강요하지 않습니다.

[English](README.md) | 한국어

## 막아주는 문제

- pull request나 commit이면 충분한 구현 세부사항을 ADR로 만드는 일
- 그럴듯한 처리량, 비용, 승인, 사고, 대안을 지어내는 일
- 수락 근거 없이 상태를 `Accepted`로 정하는 일
- 선택한 대안의 단점을 숨긴 홍보문 같은 ADR
- 이미 구현된 과거 결정을 덮어써 시스템의 변화 이유를 지우는 일

## 무엇을 얻는가

| 제공 기능 | 작동 방식 | 얻는 이점 |
|---|---|---|
| ADR 필요성 판별 | 되돌림 비용, 경계, 장기 의존성, 기본값 이탈, 반복 논쟁 가능성을 점검합니다 | 신뢰할 수 있을 만큼 작은 결정 기록을 유지합니다 |
| 근거 분류 | 확인된 사실, 추론, 미확인을 분리합니다 | 모르는 것을 지어내지 않고 불확실성을 보존합니다 |
| 공통 결정 기준 | 실제 대안을 같은 concern과 driver로 비교합니다 | 선택한 trade-off를 다시 검토할 수 있습니다 |
| 확인 방법과 재검토 조건 | 준수 여부의 증거와 결정을 다시 볼 조건을 적습니다 | ADR이 영구 교리가 아니라 갱신 가능한 결정이 됩니다 |
| 과거 보존 lifecycle | 구현된 결정이 바뀌면 새 ADR과 supersession 링크를 만듭니다 | 시스템이 변해온 이유가 남습니다 |

## 작업 흐름

**Locate → Qualify → Frame → Compare → Record → Verify** 순서로 진행합니다.

1. 저장소 지침, 현재 아키텍처 근거, 기존 ADR 관례를 읽습니다.
2. 선택이 ADR을 남길 만큼 중요한지 판단합니다.
3. 사실, 추론, 미확인, concern, 제약, decision driver를 분리합니다.
4. 실제로 검토한 대안만 비교하고, 중요한 결정에만 ATAM-lite trade-off를 적용합니다.
5. 저장소의 경로, 번호, 템플릿, 상태 용어를 따라 결정 하나를 기록합니다.
6. 근거, 결과, 확인 방법, 재검토 조건, 링크, 과거 보존을 검증합니다.

ADR이 과하면 그 사실을 밝히고 더 작은 issue, pull request, commit, design note를 권합니다.

## 설치

저장소를 복제하고 `skills/write-adr`를 사용자 skills 디렉터리로 복사합니다.

```sh
git clone https://github.com/robfold/architecture-decisions.git
cd architecture-decisions
mkdir -p ~/.agents/skills
cp -R skills/write-adr ~/.agents/skills/
```

Codex에서만 찾게 하려면 같은 디렉터리를 `~/.codex/skills/`로 복사합니다.

## 사용

결정과 현재 확보된 근거를 `$write-adr`에 전달합니다.

```text
$write-adr 이 Rails 서비스에 Redis와 Sidekiq를 추가할지 결정 중이야. 기존 ADR을 확인하고 새 ADR이 필요한지 판단한 뒤, 수치나 승인 근거를 지어내지 말고 초안을 써줘.
```

스킬은 저장소의 기존 관례를 먼저 따릅니다. 관례가 없다면 맥락과 concern, decision driver, 검토한 대안, 결정, 결과, 확인 방법, 재검토 조건, 링크로 구성한 작은 형식을 사용합니다.

## 경계

- ADR CLI, 웹앱, 런타임 의존성을 만들지 않습니다.
- 특정 폴더, 번호 체계, 템플릿을 강제하지 않습니다.
- 정식 ATAM 워크숍을 요구하지 않습니다.
- 승인, commit, 공개, 외부 시스템 write를 자동으로 수행하지 않습니다.
- 모든 설계 선택을 아키텍처라고 부르지 않습니다.

## 시험

```sh
python3 -m unittest discover -s tests
```

## 근거 자료

- Michael Nygard, [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html)
- [ISO 42010 conceptual model](https://www.iso-architecture.org/ieee-1471/cm/)
- [Markdown Architectural Decision Records (MADR)](https://adr.github.io/madr/)
- CMU Software Engineering Institute, [The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/)
- Martin Fowler, [Architecture Decision Record](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html)
- Matt Pocock, [`mattpocock/skills` domain-modeling ADR 형식](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) (MIT): "맥락 없이 보면 놀라운 선택" 기준과 한 문단짜리 최소 기록. 아이디어만 가져왔고 문장은 새로 썼습니다.

## 라이선스

MIT. Copyright (c) 2026 Rob.
