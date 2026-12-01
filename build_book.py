# -*- coding: utf-8 -*-
"""构建入口（薄壳）。引擎在 _series/tools/bookkit，配置在同目录 build_config.py。

2026-12-01 收敛：此前 11 个仓各有一份 800—1070 行的 build_book.py，三个版本各自演化。
现在只剩这一份入口 + build_config.py；改版式请改 _series/tools/bookkit/book.py。
"""
import os
import sys

_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_ROOT, "..", "_series", "tools"))

from bookkit.book import run  # noqa: E402

if __name__ == "__main__":
    run(__file__)
