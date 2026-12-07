# job-prep-kr Skill을 claude.ai 수동 업로드용 zip으로 묶는다 (마켓플레이스 설치가 기본, 이 zip은 예비용).
# 사용법 (PowerShell): .\build.ps1   → dist\job-prep-kr.zip
$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$skill = Join-Path $root "plugins\job-prep-kr\skills\job-prep-kr"
$dist = Join-Path $root "dist"
if (-not (Test-Path (Join-Path $skill "SKILL.md"))) { throw "plugins\job-prep-kr\skills\job-prep-kr\SKILL.md가 없습니다." }
New-Item -ItemType Directory -Force -Path $dist | Out-Null
$zip = Join-Path $dist "job-prep-kr.zip"
if (Test-Path $zip) { Remove-Item $zip }
# 폴더 자체가 zip의 루트가 되도록 묶는다 (job-prep-kr/SKILL.md)
Compress-Archive -Path $skill -DestinationPath $zip
Write-Host "완료: $zip"
Write-Host "claude.ai > Customize > Skills 에서 업로드하세요."
