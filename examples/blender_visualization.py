"""Utilitarios para criar cenas de particulas a partir de trajetorias."""
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector


def render_particle_trajectory(
    positions: np.ndarray,
    types: np.ndarray,
    output_dir: Path,
    name: str,
) -> tuple[Path, Path]:
    blend_path = output_dir / f"{name}.blend"
    video_path = output_dir / f"{name}.mp4"

    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)

    palette = [
        (0.85, 0.18, 0.12, 1.0),
        (0.12, 0.35, 0.9, 1.0),
        (0.15, 0.75, 0.3, 1.0),
        (0.9, 0.65, 0.1, 1.0),
    ]
    materials = {}
    particles = []
    for particle_index, particle_type in enumerate(types):
        particle_type = int(particle_type)
        if particle_type not in materials:
            material = bpy.data.materials.new(name=f"ParticleType_{particle_type}")
            material.diffuse_color = palette[particle_type % len(palette)]
            material.use_nodes = True
            material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (
                material.diffuse_color
            )
            materials[particle_type] = material

        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=16,
            ring_count=8,
            radius=0.25,
            location=positions[0, :, particle_index],
        )
        particle = bpy.context.object
        particle.name = f"Particle_{particle_index:02d}_Type_{particle_type}"
        particle.data.materials.append(materials[particle_type])
        particles.append(particle)

    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = len(positions)
    bounds_min = positions.min(axis=(0, 2))
    bounds_max = positions.max(axis=(0, 2))
    center = (bounds_min + bounds_max) / 2
    extent = max(float(np.max(bounds_max - bounds_min)), 2.0)

    camera_data = bpy.data.cameras.new("SimulationCamera")
    camera = bpy.data.objects.new("SimulationCamera", camera_data)
    scene.collection.objects.link(camera)
    camera.location = center + Vector((extent, -extent, extent))
    camera.rotation_euler = (Vector(center) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = extent * 2.4
    scene.camera = camera

    light_data = bpy.data.lights.new("SimulationLight", type="AREA")
    light_data.energy = 1800
    light_data.size = extent
    light = bpy.data.objects.new("SimulationLight", light_data)
    scene.collection.objects.link(light)
    light.location = center + Vector((0, -extent, extent * 1.5))
    light.rotation_euler = (Vector(center) - light.location).to_track_quat("-Z", "Y").to_euler()

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 8
    scene.render.resolution_x = 640
    scene.render.resolution_y = 480
    scene.render.resolution_percentage = 50
    scene.render.fps = 24
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.filepath = str(video_path.resolve())

    for frame_index, frame_positions in enumerate(positions, start=1):
        scene.frame_set(frame_index)
        for particle_index, particle in enumerate(particles):
            particle.location = frame_positions[:, particle_index]
            particle.keyframe_insert(data_path="location", frame=frame_index)

    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    bpy.ops.render.render(animation=True)
    return blend_path, video_path

