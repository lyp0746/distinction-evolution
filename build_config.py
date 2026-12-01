# -*- coding: utf-8 -*-
"""distinction-evolution 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'distinction-evolution'

FRONT = [
    ('总纲\u3000现实中不存在无限', 'front_finitude.html', 'finitude'),
    ('先读这一页\u3000五个可复算的事实', 'front_hardcore.html', 'hardcore'),
    ('前言\u3000为什么把“统一”降级为“可检验的操作”', 'front_preface.html', 'preface'),
    ('十分钟读懂本书', 'front_quickstart.html', 'quickstart'),
    ('阅读合约\u3000本书向你承诺什么，又不承诺什么', 'front_theorymap.html', 'theorymap'),
    ('术语、记号与断言分级速查', 'front_terms.html', 'terms'),
]

BACK = [
    ('结语\u3000一份开放的邀请', 'back_epilogue.html', 'apxe'),
    ('本系列（九本书）', 'back_popular_guide.html', 'apxp'),
    ('参考文献', 'back_references.html', 'apxr'),
    ('术语表', 'back_glossary.html', 'apxg'),
    ('附录 A\u3000形式化与证明', 'appendix_a.html', 'apxA'),
    ('附录 B\u3000数据与案例', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000工具与清单', 'appendix_d.html', 'apxC'),
    ('附录 D\u3000可证伪登记簿（append-only）', 'appendix_e.html', 'apxD'),
    ('附录 E\u3000定理与命题索引', 'appendix_f.html', 'apxE'),
    ('附录 F\u3000术语中英对照', 'appendix_f2.html', 'apxF'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
