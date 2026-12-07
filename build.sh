#!/usr/bin/env bash
# job-prep-kr Skill을 claude.ai 업로드용 zip으로 묶는다. 사용법: ./build.sh → dist/job-prep-kr.zip
set -euo pipefail
cd "$(dirname "$0")"
[ -f job-prep-kr/SKILL.md ] || { echo "job-prep-kr/SKILL.md가 없습니다."; exit 1; }
mkdir -p dist
rm -f dist/job-prep-kr.zip
zip -rq dist/job-prep-kr.zip job-prep-kr -x '*/__pycache__/*' '*.pyc' '*/.DS_Store'
echo "완료: dist/job-prep-kr.zip"
