"""Blender headless script to generate and export a 3D Venlo Glasshouse (.glb).

Usage (once Blender 3.6+ / 4.x is installed):
    blender --background --python tools/export_venlo_greenhouse_blender.py

Exports:
    docs/site/assets/venlo_greenhouse.glb

Named scene nodes recognized by ``docs/site/kassim_3d_greenhouse.html``:
    - RoofVent_Lee_Pivot / RoofVent_Wind_Pivot (animated hinged roof vents)
    - EnergyScreen / BlackoutScreen (animated sliding screens)
    - HeatingPipes (emissive glow driven by heating output)
    - LEDBars (emissive glow driven by LED activation)
    - CropRows (indoor tomato/cucumber canopy rows)
    - GlassShell / AluminumFrame / ConcreteFloor
"""

from __future__ import annotations

from pathlib import Path
import math

try:
    import bpy
except ImportError as exc:
    raise SystemExit(
        "This script must be run inside Blender:\n"
        "  blender --background --python tools/export_venlo_greenhouse_blender.py"
    ) from exc


ROOT = Path(__file__).resolve().parents[1]
OUT_GLB = ROOT / "docs" / "site" / "assets" / "venlo_greenhouse.glb"


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_material(name: str, color, *, roughness: float = 0.4, metallic: float = 0.0, alpha: float = 1.0, emission=None):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        mat.blend_method = "BLEND"
    if emission is not None and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 0.0
    return mat


def add_box(name: str, location, scale, mat, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    if parent is not None:
        obj.parent = parent
    return obj


def build_venlo_greenhouse() -> None:
    clear_scene()
    OUT_GLB.parent.mkdir(parents=True, exist_ok=True)

    # Materials
    m_floor = make_material("ConcreteFloorMat", (0.78, 0.80, 0.78), roughness=0.85)
    m_frame = make_material("AluminumFrameMat", (0.72, 0.75, 0.78), roughness=0.35, metallic=0.8)
    m_glass = make_material("GlassMat", (0.80, 0.93, 0.96), roughness=0.08, alpha=0.22)
    m_screen_e = make_material("EnergyScreenMat", (0.94, 0.96, 0.98), roughness=0.6, alpha=0.45)
    m_screen_b = make_material("BlackoutScreenMat", (0.12, 0.14, 0.16), roughness=0.8, alpha=0.92)
    m_pipe = make_material("HeatingPipeMat", (0.55, 0.25, 0.18), roughness=0.35, metallic=0.6, emission=(1.0, 0.35, 0.08))
    m_led = make_material("LEDBarMat", (0.95, 0.72, 0.95), roughness=0.2, emission=(0.95, 0.38, 0.92))
    m_crop = make_material("CropCanopyMat", (0.14, 0.46, 0.18), roughness=0.75)

    # Dimensions: 12m wide (3 Venlo bays of 4m) x 16m long x 4.5m gutter, 5.5m ridge
    width, length, gutter_h = 12.0, 16.0, 4.5
    add_box("ConcreteFloor", (0.0, 0.0, -0.05), (width + 1.0, length + 1.0, 0.10), m_floor)

    # Side walls (glass + vertical aluminum posts)
    add_box("GlassWall_Left", (-width / 2, 0.0, gutter_h / 2), (0.04, length, gutter_h), m_glass)
    add_box("GlassWall_Right", (width / 2, 0.0, gutter_h / 2), (0.04, length, gutter_h), m_glass)
    add_box("GlassWall_Front", (0.0, -length / 2, gutter_h / 2), (width, 0.04, gutter_h), m_glass)
    add_box("GlassWall_Back", (0.0, length / 2, gutter_h / 2), (width, 0.04, gutter_h), m_glass)

    for bx in (-6.0, -2.0, 2.0, 6.0):
        for by in (-8.0, -4.0, 0.0, 4.0, 8.0):
            add_box(f"Post_{bx}_{by}", (bx, by, gutter_h / 2), (0.10, 0.10, gutter_h), m_frame)
        add_box(f"Gutter_{bx}", (bx, 0.0, gutter_h), (0.14, length, 0.12), m_frame)

    # 3 Venlo roof bays + hinged vent pivots
    roof_slope = math.atan2(1.0, 2.0)  # rise 1m over half-bay 2m
    roof_len = math.hypot(2.0, 1.0)
    for idx, bay_cx in enumerate((-4.0, 0.0, 4.0)):
        add_box(f"Ridge_{idx}", (bay_cx, 0.0, gutter_h + 1.0), (0.10, length, 0.10), m_frame)
        # Left & right pitched roof panels
        l_roof = add_box(f"RoofGlass_L_{idx}", (bay_cx - 1.0, 0.0, gutter_h + 0.5), (roof_len, length, 0.04), m_glass)
        l_roof.rotation_euler = (0.0, -roof_slope, 0.0)
        r_roof = add_box(f"RoofGlass_R_{idx}", (bay_cx + 1.0, 0.0, gutter_h + 0.5), (roof_len, length, 0.04), m_glass)
        r_roof.rotation_euler = (0.0, roof_slope, 0.0)

        # Hinged Leeward & Windward roof vents
        bpy.ops.object.empty_add(type="PLAIN_AXES", location=(bay_cx, 0.0, gutter_h + 1.0))
        lee_pivot = bpy.context.active_object
        lee_pivot.name = f"RoofVent_Lee_Pivot_{idx}"
        vent_l = add_box(f"RoofVent_Lee_{idx}", (-0.65, 0.0, -0.32), (1.3, length * 0.7, 0.06), m_frame, parent=lee_pivot)
        vent_l.rotation_euler = (0.0, -roof_slope, 0.0)

        bpy.ops.object.empty_add(type="PLAIN_AXES", location=(bay_cx, 0.0, gutter_h + 1.0))
        wind_pivot = bpy.context.active_object
        wind_pivot.name = f"RoofVent_Wind_Pivot_{idx}"
        vent_r = add_box(f"RoofVent_Wind_{idx}", (0.65, 0.0, -0.32), (1.3, length * 0.7, 0.06), m_frame, parent=wind_pivot)
        vent_r.rotation_euler = (0.0, roof_slope, 0.0)

    # Energy screen & Blackout screen planes
    add_box("EnergyScreen", (0.0, 0.0, gutter_h - 0.18), (width - 0.2, length - 0.2, 0.02), m_screen_e)
    add_box("BlackoutScreen", (0.0, 0.0, gutter_h - 0.26), (width - 0.2, length - 0.2, 0.02), m_screen_b)

    # 6 Crop rows + Heating pipes + Overhead LED bars
    for i, rx in enumerate((-4.8, -2.9, -1.0, 1.0, 2.9, 4.8)):
        add_box(f"CropRow_{i}", (rx, 0.0, 1.15), (0.85, length - 2.0, 1.7), m_crop)
        add_box(f"HeatingPipe_{i}_L", (rx - 0.55, 0.0, 0.22), (0.08, length - 1.5, 0.08), m_pipe)
        add_box(f"HeatingPipe_{i}_R", (rx + 0.55, 0.0, 0.22), (0.08, length - 1.5, 0.08), m_pipe)
        add_box(f"LEDBar_{i}", (rx, 0.0, 3.65), (0.18, length - 2.2, 0.08), m_led)

    bpy.ops.export_scene.gltf(filepath=str(OUT_GLB), export_format="GLB")
    print(f"Exported 3D Venlo Glasshouse GLB -> {OUT_GLB}")


if __name__ == "__main__":
    build_venlo_greenhouse()
