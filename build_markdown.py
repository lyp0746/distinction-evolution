# -*- coding: utf-8 -*-
"""Markdown 导出入口（薄壳）。引擎：_series/tools/bookkit/markdown.py。"""
import os
import sys

_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_ROOT, "..", "_series", "tools"))

from bookkit.markdown import run  # noqa: E402

if __name__ == "__main__":
    run(__file__)
