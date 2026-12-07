# AGENTS.md

이 저장소는 claude.ai Skill `job-prep-kr`(국내 취업 준비 도우미)의 원본이다. 에이전트가 저장소 관리를 맡는다: 사용자가 매번 지시하지 않아도 아래 규칙대로 정리, 커밋, 푸시한다.

## 작업 방식
- 사용자와는 한국어로 대화한다.
- 작업이 끝나면 따로 묻지 않고 정리, 커밋, 푸시까지 한다.
- `main`에는 직접 커밋하거나 머지하지 않는다. `main`으로 가는 PR은 사용자가 요청할 때만 만든다.

## Git 규칙
- 작업 브랜치: `dev`. 푸시: `git push origin dev`.
- 커밋은 관심사별로 나눈다 (스킬 본체 / 샘플·테스트 / 빌드 / 문서).
- 메시지 형식: `type(scope): 한국어 요약` (Conventional Commits).
  - type: `feat`, `fix`, `docs`, `build`, `refactor`, `chore`, `test`
  - scope 예: `skill`, `workflow`, `template`, `script`, `sample`, `ignore`
- 커밋 전에 `git status`로 미추적 파일을 확인하고, 아래 금지 항목이 섞이지 않았는지 본다.

## 커밋 금지
- `profile/`: 실제 개인 프로필 (`.gitignore`에 있음)
- `dist/`: 빌드 산출물
- 실명, 연락처, 실제 이력 같은 개인정보. `profile-sample/`과 `tests/postings/`에는 가상의 정보만 넣는다.
- API 키, 토큰 같은 비밀 값

## 구조
```
.claude-plugin/marketplace.json   마켓플레이스 정의 (저장소 = 마켓플레이스)
plugins/job-prep-kr/
  .claude-plugin/plugin.json      플러그인 정의, version
  skills/job-prep-kr/             Skill 본체 (SKILL.md가 진입점)
    workflows/        기능별 절차
    references/       자소서/이력서 가이드, roles/ 직군별 키워드
    templates/        프로필·리포트·서류 양식
    scripts/          count_chars.py(글자 수), make_docx.py(docx 변환)
profile-sample/     가상의 예시 프로필
tests/README.md     수동 시험 사례
build.ps1, build.sh dist/job-prep-kr.zip 패키징 (수동 업로드 예비용)
```

## 수정할 때 확인할 것
- `SKILL.md` frontmatter의 `name`과 `description`을 유지한다. `description`이 트리거 조건이다.
- 기능, 모드, 폴더 구성이 바뀌면 `README.md`도 함께 고친다.
- 새 직군을 추가하면 `references/roles/<직군>.md`를 만들고 `workflows/profile-setup.md`의 직군 선택지에 추가한다.
- 동작이 바뀌면 `tests/README.md`의 시험 사례도 갱신한다.
- Skill 동작이 바뀌는 변경은 `plugins/job-prep-kr/.claude-plugin/plugin.json`의 `version`을 올린다 (기능 추가 0.x.0, 수정 0.0.x). 버전이 같으면 설치된 곳에 업데이트가 가지 않는다.
- 마켓플레이스 검증: `claude plugin validate .` (Claude Code CLI가 있을 때).
- 패키징 확인: Windows는 `.\build.ps1`, bash는 `./build.sh`. 결과물은 `dist/job-prep-kr.zip`.
- `.sh` 파일은 LF 줄바꿈을 유지한다 (`.gitattributes`).
