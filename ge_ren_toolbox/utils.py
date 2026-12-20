# SPDX-License-Identifier: GPL-3.0-or-later
"""纯函数工具，刻意不 import bpy。

这样这一层可以直接在 Blender 外面跑 pytest，逻辑出 bug 时不用反复开 Blender 验证。
"""

from __future__ import annotations

import re
from typing import Iterable, Iterator, Sequence

_TRAILING_INDEX = re.compile(r"^(?P<base>.*?)(?P<index>\.\d+)?$")
_INVALID_CHARS = re.compile(r"[^\w\-]+", flags=re.UNICODE)


def add_vectors(a: Sequence[float], b: Sequence[float]) -> tuple[float, float, float]:
    """逐分量相加，返回三元组；输入不足三位时按 0 补齐。"""
    ax, ay, az = _pad3(a)
    bx, by, bz = _pad3(b)
    return (ax + bx, ay + by, az + bz)


def _pad3(values: Sequence[float]) -> tuple[float, float, float]:
    items = list(values)[:3]
    items += [0.0] * (3 - len(items))
    return items[0], items[1], items[2]


def sanitize_name(name: str, fallback: str = "item") -> str:
    """把任意字符串清洗成可用作后缀/名字的片段，空结果回退到 fallback。"""
    cleaned = _INVALID_CHARS.sub("_", name or "").strip("_")
    return cleaned or fallback


def base_name(name: str) -> str:
    """去掉 Blender 自动追加的 `.001` 类重复后缀。"""
    match = _TRAILING_INDEX.match(name or "")
    return match.group("base") if match else (name or "")


def chunked(items: Iterable, size: int) -> Iterator[list]:
    """按固定大小切块，便于分批处理大批量物体。"""
    if size <= 0:
        raise ValueError("size must be positive")
    buffer: list = []
    for item in items:
        buffer.append(item)
        if len(buffer) >= size:
            yield buffer
            buffer = []
    if buffer:
        yield buffer
