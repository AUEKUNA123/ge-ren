# SPDX-License-Identifier: GPL-3.0-or-later
"""可保存的自定义属性。

挂在 Scene 上的参数跟着 .blend 文件走，适合“这个场景怎么处理”的设置；
挂在 Object 上的参数适合“这个物体是什么”的标记。
"""

import bpy


class GRT_SceneProperties(bpy.types.PropertyGroup):
    """场景级参数，通过 context.scene.grt 访问。"""

    target_object: bpy.props.PointerProperty(
        type=bpy.types.Object,
        name="Target Object",
        description="Operator 作用的默认目标物体",
    )
    offset: bpy.props.FloatVectorProperty(
        name="Offset",
        description="Apply Offset 使用的位移量",
        size=3,
        default=(1.0, 0.0, 0.0),
        subtype="TRANSLATION",
        unit="LENGTH",
    )
    iterations: bpy.props.IntProperty(
        name="Iterations",
        description="重复执行次数",
        default=1,
        min=1,
        max=64,
    )


class GRT_ObjectProperties(bpy.types.PropertyGroup):
    """物体级标记，通过 obj.grt 访问。"""

    tag: bpy.props.StringProperty(
        name="Tag",
        description="给物体打的自由标记，方便批量筛选",
        default="",
    )
    enabled: bpy.props.BoolProperty(
        name="Enabled",
        description="是否参与批量处理",
        default=True,
    )


CLASSES = (
    GRT_SceneProperties,
    GRT_ObjectProperties,
)


def register() -> None:
    for cls in CLASSES:
        bpy.utils.register_class(cls)
    bpy.types.Scene.grt = bpy.props.PointerProperty(type=GRT_SceneProperties)
    bpy.types.Object.grt = bpy.props.PointerProperty(type=GRT_ObjectProperties)


def unregister() -> None:
    del bpy.types.Scene.grt
    del bpy.types.Object.grt
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
