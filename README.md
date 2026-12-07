# job-hunting-skill

국내 취업 준비를 돕는 claude.ai Skill `job-prep-kr`의 원본 저장소입니다. 저장소 자체가 플러그인 마켓플레이스라서 GitHub 주소로 설치하고 업데이트할 수 있습니다.

## v1 기능
0. 공고 찾기: 희망 직무와 키워드로 웹 검색해 공고 후보 목록 제시 (공식 API 키가 생기면 API 병행)
1. 채용 공고 분석 → HTML 리포트
2. 이력서/자기소개서 공고 맞춤 수정 → .docx 또는 Google 문서
3. 기업 리서치 요약 → HTML 리포트
4. 프로필 설정 (희망 직무 선택 포함)

## 저장 모드
| 모드 | 프로필 | 산출물 |
| --- | --- | --- |
| 자동 (기본) | Drive에 있으면 Drive, 없으면 프로젝트 지식/첨부 | Drive 연결 시 Drive, 아니면 대화 안 파일 |
| 프로젝트 | claude.ai 프로젝트 지식 파일, 대화 첨부 | 대화 안 파일 |
| 드라이브 | Google Drive `취업준비/프로필/` | Google Drive `취업준비/산출물/` |

대화 중 "모드: 드라이브", "모드: 프로젝트", "모드: 자동"으로 바꿉니다. 기본 모드를 고정하려면 claude.ai 프로젝트 지침에 `기본 모드: 드라이브`처럼 적어둡니다.

## 폴더 구성
```
.claude-plugin/marketplace.json   마켓플레이스 정의
plugins/job-prep-kr/
  .claude-plugin/plugin.json      플러그인 정의 (version)
  skills/job-prep-kr/             Skill 본체
    SKILL.md        진입점: 기능 선택, 공통 규칙
    workflows/        기능별 절차 (필요할 때만 읽힘)
    references/       자소서/이력서 가이드, 직군별 키워드
    templates/        프로필 양식, HTML 리포트 양식, 서류 양식
    scripts/          글자 수 세기, docx 변환
profile-sample/     가상의 예시 프로필
tests/              시험 사례
build.ps1, build.sh zip 패키징
```

## 설치 (GitHub 주소, 권장)
1. claude.ai > Customize > Plugins > Add > Add marketplace > Add from a repository
2. `lemin37-dev/job-hunting-skill` 입력 후 `job-prep-kr` 플러그인 설치
3. 업데이트: 마켓플레이스에서 "Check for updates"를 누르거나 "Sync automatically"를 켭니다. `main` 브랜치의 내용이 배포됩니다.
4. 예전에 zip으로 올린 Skill이 있으면 Customize > Skills에서 지워 중복을 없앱니다.

Claude Code에서는 다음 명령으로 설치합니다.

```
/plugin install job-prep-kr --marketplace lemin37-dev/job-hunting-skill
```

## 설치 (zip 수동 업로드, 예비용)
1. Windows PowerShell에서 `.\build.ps1` 실행 → `dist\job-prep-kr.zip`
2. claude.ai > Customize > Skills에서 zip 업로드 후 켜기

## 처음 쓸 때
- 프로젝트 모드: claude.ai에 "취업 준비" 프로젝트를 만들고 프로필 파일을 프로젝트 지식에 올리기
- 드라이브 모드: claude.ai 커넥터에서 Google Drive 연결, "프로필 설정해줘"로 `취업준비/프로필/` 생성

## 버전 올리기
- `plugins/job-prep-kr/.claude-plugin/plugin.json`의 `version`을 올려야 설치된 곳에 업데이트가 갑니다. 버전이 같으면 새 커밋이 있어도 업데이트되지 않습니다.
- 규칙: 기능 추가는 두 번째 자리(0.2.0 → 0.3.0), 수정은 세 번째 자리(0.2.0 → 0.2.1).
- 흐름: `dev`에서 작업 → 버전 올림 → `main`으로 PR 머지 → claude.ai에서 업데이트 확인.

## 주의
- 자동 수집을 금지한 채용 사이트(예: 직행 zighang.com)는 공고 찾기에서 제외합니다. 비공개 API는 쓰지 않습니다.
- 실제 개인 프로필은 이 저장소나 Skill zip에 넣지 않습니다.
- 모바일 앱에서 커스텀 Skill 동작, Skill과 프로젝트 지식의 조합, Drive 파일 생성 범위는 설치 후 직접 확인이 필요합니다.
