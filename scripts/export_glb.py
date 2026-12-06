"""Export one Blender collection to GLB using only properties supported by this Blender version."""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
import bpy


def export_collection(collection_name: str, output_path: str, export_animations=False):
    collection = bpy.data.collections.get(collection_name)
    if collection is None:
        raise ValueError('Collection not found: ' + collection_name)
    objects = [obj for obj in collection.all_objects if obj.type in {'MESH', 'CURVE', 'SURFACE', 'FONT', 'ARMATURE', 'EMPTY'}]
    if not objects:
        raise ValueError('Collection contains no exportable objects: ' + collection_name)

    if not hasattr(bpy.ops, 'export_scene') or not hasattr(bpy.ops.export_scene, 'gltf'):
        raise RuntimeError('glTF exporter is unavailable in this Blender installation')

    output = Path(output_path).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    view_layer_objects = list(bpy.context.view_layer.objects)
    previous_selection = [obj for obj in view_layer_objects if obj.select_get()]
    previous_active = bpy.context.view_layer.objects.active
    previous_mode = bpy.context.mode
    try:
        if previous_mode != 'OBJECT' and bpy.context.object is not None:
            bpy.ops.object.mode_set(mode='OBJECT')
        for obj in view_layer_objects:
            obj.select_set(False)
        selected = []
        for obj in objects:
            if obj.name in bpy.context.view_layer.objects:
                obj.select_set(True)
                selected.append(obj)
        if not selected:
            raise RuntimeError('No collection objects are available in the active view layer')
        bpy.context.view_layer.objects.active = next((o for o in selected if o.type == 'MESH'), selected[0])

        operator = bpy.ops.export_scene.gltf
        supported = {p.identifier for p in operator.get_rna_type().properties}
        kwargs = {'filepath': str(output), 'export_format': 'GLB'}
        if 'use_selection' in supported:
            kwargs['use_selection'] = True
        elif 'export_selected' in supported:
            kwargs['export_selected'] = True
        else:
            raise RuntimeError('Exporter cannot restrict output to selected objects')
        if 'use_active_scene' in supported:
            kwargs['use_active_scene'] = True
        else:
            raise RuntimeError('Exporter cannot restrict output to the active scene')
        if 'export_apply' in supported:
            kwargs['export_apply'] = True
        if 'export_materials' in supported:
            kwargs['export_materials'] = 'EXPORT'
        if 'export_cameras' in supported:
            kwargs['export_cameras'] = False
        if 'export_lights' in supported:
            kwargs['export_lights'] = False
        if 'export_animations' in supported:
            kwargs['export_animations'] = bool(export_animations)
        if 'export_texcoords' in supported:
            kwargs['export_texcoords'] = True
        if 'export_normals' in supported:
            kwargs['export_normals'] = True

        if not operator.poll():
            raise RuntimeError('glTF export operator poll failed in current Blender context')
        result = operator(**kwargs)
        if 'FINISHED' not in result:
            raise RuntimeError('glTF exporter did not finish: ' + repr(result))
        if not output.exists() or output.stat().st_size == 0:
            raise RuntimeError('Exporter reported success but GLB file is missing or empty')
        return {'path': str(output), 'bytes': output.stat().st_size, 'objects': [o.name for o in selected]}
    finally:
        for obj in view_layer_objects:
            try:
                obj.select_set(False)
            except Exception:
                pass
        for obj in previous_selection:
            if obj.name in bpy.context.view_layer.objects:
                obj.select_set(True)
        if previous_active and previous_active.name in bpy.context.view_layer.objects:
            bpy.context.view_layer.objects.active = previous_active
        if previous_mode != 'OBJECT' and bpy.context.object is not None:
            try:
                bpy.ops.object.mode_set(mode=previous_mode.replace('_MESH', ''))
            except Exception:
                pass


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    parser = argparse.ArgumentParser(description='Export a Blender collection to GLB')
    parser.add_argument('--collection', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--animations', action='store_true')
    args = parser.parse_args(argv)
    result = export_collection(args.collection, args.output, args.animations)
    print('GLB_EXPORT_OK:', result)


if __name__ == '__main__':
    main()
