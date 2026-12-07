"""Utilitarios Blender compartilhados pelos exemplos."""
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

def render_spin_trajectory(
    spins: np.ndarray,
    output_dir: Path,
    name: str,
) -> tuple[Path, Path]:
    if spins.ndim != 4 or spins.shape[1] != 3:
        raise ValueError("spins must have shape (frames, 3, rows, columns).")

    n_frames, _, rows, columns = spins.shape
    blend_path = output_dir / f"{name}.blend"
    video_path = output_dir / f"{name}.mp4"

    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)

    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = n_frames

    arrow_material = bpy.data.materials.new(name="SpinArrow")
    arrow_material.diffuse_color = (0.95, 0.35, 0.12, 1.0)
    arrow_material.use_nodes = True
    arrow_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (
        arrow_material.diffuse_color
    )
    plane_material = bpy.data.materials.new(name="SpinPlane")
    plane_material.diffuse_color = (0.08, 0.1, 0.14, 1.0)
    plane_material.use_nodes = True
    plane_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (
        plane_material.diffuse_color
    )

    bpy.ops.mesh.primitive_plane_add(
        size=max(rows, columns) + 1.0,
        location=(0.0, 0.0, -0.05),
    )
    plane = bpy.context.object
    plane.name = "SpinLattice"
    plane.data.materials.append(plane_material)

    arrows = []
    segments = 10
    shaft_radius = 0.035
    shaft_top = 0.68
    head_radius = 0.12
    arrow_tip = 1.0
    for row in range(rows):
        for column in range(columns):
            vertices = []
            for z_value, radius in (
                (0.0, shaft_radius),
                (shaft_top, shaft_radius),
                (shaft_top, head_radius),
            ):
                vertices.extend(
                    (
                        radius * np.cos(2.0 * np.pi * segment / segments),
                        radius * np.sin(2.0 * np.pi * segment / segments),
                        z_value,
                    )
                    for segment in range(segments)
                )
            tip_index = len(vertices)
            vertices.append((0.0, 0.0, arrow_tip))
            faces = [tuple(reversed(range(segments)))]
            for segment in range(segments):
                following = (segment + 1) % segments
                faces.append((segment, following, segments + following, segments + segment))
                faces.append(
                    (
                        segments + segment,
                        segments + following,
                        2 * segments + following,
                        2 * segments + segment,
                    )
                )
                faces.append((2 * segments + segment, 2 * segments + following, tip_index))

            mesh = bpy.data.meshes.new(f"SpinArrowMesh_{row}_{column}")
            mesh.from_pydata(vertices, [], faces)
            mesh.update()
            arrow = bpy.data.objects.new(f"Spin_{row}_{column}", mesh)
            scene.collection.objects.link(arrow)
            arrow.data.materials.append(arrow_material)
            arrow.location = (
                column - (columns - 1) / 2,
                row - (rows - 1) / 2,
                0.0,
            )
            arrow.rotation_mode = "QUATERNION"
            arrows.append(arrow)

    extent = float(max(rows, columns))
    center = Vector((0.0, 0.0, 0.0))
    camera_data = bpy.data.cameras.new("SpinCamera")
    camera = bpy.data.objects.new("SpinCamera", camera_data)
    scene.collection.objects.link(camera)
    camera.location = center + Vector((extent * 0.9, -extent * 1.5, extent * 1.8))
    camera.rotation_euler = (center - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = extent * 1.8
    scene.camera = camera

    light_data = bpy.data.lights.new("SpinLight", type="AREA")
    light_data.energy = 1800
    light_data.size = extent
    light = bpy.data.objects.new("SpinLight", light_data)
    scene.collection.objects.link(light)
    light.location = center + Vector((0.0, -extent, extent * 1.5))
    light.rotation_euler = (center - light.location).to_track_quat("-Z", "Y").to_euler()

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

    for frame_index, frame_spins in enumerate(spins, start=1):
        scene.frame_set(frame_index)
        spin_index = 0
        for row in range(rows):
            for column in range(columns):
                direction = Vector(frame_spins[:, row, column].tolist()).normalized()
                arrow = arrows[spin_index]
                arrow.rotation_quaternion = direction.to_track_quat("Z", "Y")
                arrow.keyframe_insert(data_path="rotation_quaternion", frame=frame_index)
                spin_index += 1

    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    bpy.ops.render.render(animation=True)
    return blend_path, video_path


def render_probability_trajectory(
    probabilities: np.ndarray,
    output_dir: Path,
    name: str,
    labels: tuple[str, ...] | None = None,
) -> tuple[Path, Path]:
    if probabilities.ndim != 2 or probabilities.shape[0] == 0 or probabilities.shape[1] == 0:
        raise ValueError("probabilities must have shape (frames, states).")
    if not np.all(np.isfinite(probabilities)):
        raise ValueError("probabilities must contain only finite values.")
    if labels is not None and len(labels) != probabilities.shape[1]:
        raise ValueError("The number of labels must match the number of states.")

    probabilities = np.clip(probabilities, 0.0, 1.0)
    n_frames, n_states = probabilities.shape
    blend_path = output_dir / f"{name}.blend"
    video_path = output_dir / f"{name}.mp4"

    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)

    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = n_frames
    palette = [
        (0.12, 0.55, 0.9, 1.0),
        (0.95, 0.35, 0.12, 1.0),
        (0.2, 0.75, 0.4, 1.0),
        (0.9, 0.7, 0.15, 1.0),
    ]
    bars = []
    for state_index in range(n_states):
        material = bpy.data.materials.new(name=f"State_{state_index}")
        material.diffuse_color = palette[state_index % len(palette)]
        material.use_nodes = True
        material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (
            material.diffuse_color
        )
        bpy.ops.mesh.primitive_cube_add(size=1.0)
        bar = bpy.context.object
        bar.name = f"Probability_State_{state_index}"
        bar.data.materials.append(material)
        bars.append(bar)

        bpy.ops.object.text_add(location=(state_index * 1.2 - 0.35, -0.5, 0.02))
        label = bpy.context.object
        label.name = f"Label_State_{state_index}"
        label.data.body = labels[state_index] if labels is not None else f"state_{state_index}"
        label.data.size = 0.2

    bpy.ops.mesh.primitive_plane_add(
        size=max(float(n_states) * 1.5, 2.0),
        location=((n_states - 1) * 0.6, 0.0, -0.02),
    )
    plane = bpy.context.object
    plane.name = "ProbabilityBaseline"
    plane_material = bpy.data.materials.new(name="ProbabilityPlane")
    plane_material.diffuse_color = (0.08, 0.1, 0.14, 1.0)
    plane.data.materials.append(plane_material)

    extent = max(float(n_states), 2.0)
    center = Vector(((n_states - 1) * 0.6, 0.0, 0.4))
    camera_data = bpy.data.cameras.new("ProbabilityCamera")
    camera = bpy.data.objects.new("ProbabilityCamera", camera_data)
    scene.collection.objects.link(camera)
    camera.location = center + Vector((extent * 0.8, -extent * 1.8, extent * 1.6))
    camera.rotation_euler = (center - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = extent * 1.8
    scene.camera = camera

    light_data = bpy.data.lights.new("ProbabilityLight", type="AREA")
    light_data.energy = 1200
    light_data.size = extent
    light = bpy.data.objects.new("ProbabilityLight", light_data)
    scene.collection.objects.link(light)
    light.location = center + Vector((0.0, -extent, extent * 1.5))
    light.rotation_euler = (center - light.location).to_track_quat("-Z", "Y").to_euler()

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

    for frame_index, frame_probabilities in enumerate(probabilities, start=1):
        scene.frame_set(frame_index)
        for state_index, probability in enumerate(frame_probabilities):
            height = max(float(probability), 0.001)
            bar = bars[state_index]
            bar.location = (state_index * 1.2, 0.0, height / 2.0)
            bar.scale = (0.35, 0.35, height / 2.0)
            bar.keyframe_insert(data_path="location", frame=frame_index)
            bar.keyframe_insert(data_path="scale", frame=frame_index)

    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    bpy.ops.render.render(animation=True)
    return blend_path, video_path
