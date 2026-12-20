# SPDX-License-Identifier: GPL-3.0-or-later
"""Ge Ren Toolbox —— Blender 插件骶架入口。

模块职责划分：
    properties.py   可保存的自定义属性（Scene / Object）
    operators.py    Operator，真正干活的动作
    ui.py           3D 视图侧栏面板
    preferences.py  Add-on 偏好设置
    utils.py        纯函数工具，不依赖 bpy

注册顺序有讲究：属性先注册，UI 最后注册，否则面板 draw 时取不到属性。
"""

bl_info = {
    "name": "Ge Ren Toolbox",
    "author": "AUEKUNA123",
    "version": (0, 1, 0),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar > Ge Ren",
    "description": "Structured skeleton: properties, operators, UI, preferences.",
    "category": "Object",
}

import bpy

from . import operators, preferences, properties, ui

# 注册顺序：属性 -> 操作 -> 偏好 -> UI
_MODULES = (properties, operators, preferences, ui)


def register() -> None:
    """按固定顺序注册所有子模块。"""
    for module in _MODULES:
        module.register()


def unregister() -> None:
    """反向注销，避免依赖已经消失的对象。"""
    for module in reversed(_MODULES):
        module.unregister()
