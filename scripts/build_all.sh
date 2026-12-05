#!/usr/bin/env bash
# 一键构建：先校验母本 md 与产物 src 一致，再出阅读版。
set -e
cd "$(dirname "$0")/.."
python3 scripts/md_build.py --check
python3 scripts/build_html.py --docs
python3 scripts/count.py --write 字数台账.md > /dev/null
echo "构建完成：$(cat VERSION)"
