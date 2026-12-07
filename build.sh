#!/usr/bin/env bash
# job-prep-kr Skill을 claude.ai 수동 업로드용 zip으로 묶는다 (마켓플레이스 설치가 기본, 이 zip은 예비용).
# 사용법: ./build.sh → dist/job-prep-kr.zip
set -euo pipefail
cd "$(dirname "$0")"
SKILLS=plugins/job-prep-kr/skills
[ -f "$SKILLS/job-prep-kr/SKILL.md" ] || { echo "$SKILLS/job-prep-kr/SKILL.md가 없습니다."; exit 1; }
mkdir -p dist
rm -f dist/job-prep-kr.zip
# 폴더 자체가 zip의 루트가 되도록 묶는다 (job-prep-kr/SKILL.md)
(cd "$SKILLS" && zip -rq ../../../dist/job-prep-kr.zip job-prep-kr -x '*/__pycache__/*' '*.pyc' '*/.DS_Store')
echo "완료: dist/job-prep-kr.zip"
