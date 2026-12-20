# SPDX-License-Identifier: GPL-3.0-or-later
"""3D 视图侧栏面板。

bl_category 决定在 N 面板里挂在哪个标签页下；
子面板通过 bl_parent_id 指向父面板的类名（Blender 用它自动生成的 bl_idname）。
"""

import bpy


class GRT_PT_main_panel(bpy.types.Panel):
    """主面板：参数 + 主操作按钮"""

    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Ge Ren"
    bl_label = "Ge Ren Toolbox"

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        props = context.scene.grt

        col = layout.column(align=True)
        col.prop(props, "offset")
        col.prop(props, "iterations")

        layout.separator()
        layout.operator("grt.apply_offset", icon="OBJECT_ORIGIN")
        layout.operator("grt.suffix_rename", icon="SORTALPHA")


class GRT_PT_target_panel(bpy.types.Panel):
    """子面板：目标物体与物体级标记"""

    bl_parent_id = "GRT_PT_main_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Ge Ren"
    bl_label = "Target & Tags"
    bl_options = {"DEFAULT_CLOSED"}

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        props = context.scene.grt

        layout.prop(props, "target_object")

        obj = context.active_object
        if obj is None:
            layout.label(text="没有活动物体", icon="INFO")
            return

        box = layout.box()
        box.label(text=f"Active: {obj.name}", icon="OBJECT_DATA")
        if hasattr(obj, "grt"):
            box.prop(obj.grt, "tag")
            box.prop(obj.grt, "enabled")


CLASSES = (
    GRT_PT_main_panel,
    GRT_PT_target_panel,
)


def register() -> None:
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister() -> None:
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
