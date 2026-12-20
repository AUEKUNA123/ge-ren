# SPDX-License-Identifier: GPL-3.0-or-later
"""Operator：真正执行动作的地方。

命名规范 bl_idname = "grt.动作名"，全小写，前缀 grt 用来避免和别的插件冲突。
需要进撤销栈的加 bl_options = {"REGISTER", "UNDO"}。
"""

import bpy
from bpy.props import StringProperty

from . import utils


class GRT_OT_apply_offset(bpy.types.Operator):
    """按场景面板里的偏移量移动所有选中物体"""

    bl_idname = "grt.apply_offset"
    bl_label = "Apply Offset"
    bl_description = "把选中物体按面板中的 Offset 移动指定次数"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context: bpy.types.Context) -> bool:
        return bool(context.selected_objects)

    def execute(self, context: bpy.types.Context):
        props = context.scene.grt
        offset = tuple(props.offset)
        count = 0

        for _ in range(props.iterations):
            for obj in context.selected_objects:
                obj.location = utils.add_vectors(obj.location, offset)
                count += 1

        self.report({"INFO"}, f"已移动 {count} 次位移")
        return {"FINISHED"}


class GRT_OT_suffix_rename(bpy.types.Operator):
    """给选中物体批量加后缀，名字自动做安全清洗"""

    bl_idname = "grt.suffix_rename"
    bl_label = "Suffix Rename"
    bl_description = "给选中物体追加后缀，非法字符会被替换为下划线"
    bl_options = {"REGISTER", "UNDO"}

    suffix: StringProperty(
        name="Suffix",
        description="追加到名字末尾的后缀",
        default="_grt",
    )

    @classmethod
    def poll(cls, context: bpy.types.Context) -> bool:
        return bool(context.selected_objects)

    def invoke(self, context: bpy.types.Context, event):
        return context.window_manager.invoke_props_dialog(self)

    def execute(self, context: bpy.types.Context):
        safe_suffix = utils.sanitize_name(self.suffix, fallback="")
        renamed = 0

        for obj in context.selected_objects:
            base = utils.base_name(obj.name)
            obj.name = f"{base}{safe_suffix}"
            renamed += 1

        if not safe_suffix:
            self.report({"WARNING"}, "后缀为空，名字被还原为基础名")
        else:
            self.report({"INFO"}, f"已重命名 {renamed} 个物体")
        return {"FINISHED"}


CLASSES = (
    GRT_OT_apply_offset,
    GRT_OT_suffix_rename,
)


def register() -> None:
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister() -> None:
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
