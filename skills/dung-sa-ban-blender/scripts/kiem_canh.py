"""Run inside Blender after opening the delivered file. Read-only scene checks."""
import json
from pathlib import Path

import bpy


def image_nodes(tree, seen):
    if tree is None or tree in seen:
        return
    seen.add(tree)
    for node in tree.nodes:
        if node.type in {"TEX_IMAGE", "TEX_ENVIRONMENT"} and node.image:
            yield node.image
        if node.type == "GROUP":
            yield from image_nodes(node.node_tree, seen)


def inspect_scene(scene):
    errors = []
    warnings = []
    camera = scene.camera
    if not camera or camera.type != "CAMERA":
        errors.append("Thiếu camera mặc định.")
    depsgraph = bpy.context.evaluated_depsgraph_get()
    meshes = [inst.object.name for inst in depsgraph.object_instances
              if inst.object.type == "MESH" and len(inst.object.data.polygons) > 0]
    if not meshes:
        errors.append("Không thấy mesh có mặt trong view layer đang mở.")
    materials = {slot.material for obj in scene.objects for slot in obj.material_slots if slot.material}
    owners = list(materials)
    if scene.world:
        owners.append(scene.world)
    seen = set()
    images = {image for owner in owners for image in image_nodes(owner.node_tree, seen)}
    for image in sorted(images, key=lambda item: item.name):
        if image.source != "FILE":
            warnings.append(f"Kiểm riêng ảnh {image.source}: {image.name}")
            continue
        if image.packed_file:
            continue
        path = Path(bpy.path.abspath(image.filepath, library=image.library))
        if path.is_file():
            warnings.append(f"Ảnh ngoài cần giao cùng cảnh: {image.name}")
        else:
            errors.append(f"Thiếu ảnh: {image.name} ({path})")
    return {"scene": scene.name, "camera": camera.name if camera else None,
            "mesh_instances": len(meshes), "images": len(images),
            "warnings": warnings, "errors": errors}


result = inspect_scene(bpy.context.scene)
print(json.dumps(result, ensure_ascii=False, indent=2), flush=True)
if result["errors"]:
    raise RuntimeError("Cần sửa lỗi trong file Blender.")
