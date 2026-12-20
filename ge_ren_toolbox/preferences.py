# SPDX-License-Identifier: GPL-3.0-or-later
"""Add-on 偏好设置。

bl_idname = __package__：Extension 模式下包名是 manifest 里的 id，
传统安装模式下是文件夹名，用 __package__ 两种情况都能对上。
"""

import bpy
from bpy.props import BoolProperty, FloatProperty


class GRT_AddonPreferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    show_advanced: BoolProperty(
        name="Show Advanced Options",
        description="在面板里显示额外参数",
        default=False,
    )
    offset_step: FloatProperty(
        name="Quick Offset Step",
        description="快捷微调时每次的步长",
        default=0.1,
        min=0.001,
        max=100.0,
        subtype="DISTANCE",
        unit="LENGTH",
    )

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        layout.prop(self, "show_advanced")
        col = layout.column()
        col.enabled = self.show_advanced
        col.prop(self, "offset_step")


CLASSES = (GRT_AddonPreferences,)


def register() -> None:
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister() -> None:
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
