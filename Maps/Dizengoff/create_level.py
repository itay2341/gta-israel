"""Run inside Unreal Editor with the Python Editor Script Plugin enabled."""
from pathlib import Path
import unreal as ue

ROOT = "/Game/Dizengoff"
LEVEL = ROOT + "/DizengoffTrial"
assets = ue.EditorAssetLibrary
levels = ue.get_editor_subsystem(ue.LevelEditorSubsystem)
actors = ue.get_editor_subsystem(ue.EditorActorSubsystem)
assets.make_directory(ROOT)
task = ue.AssetImportTask()
task.filename = str(Path(__file__).with_name("Dizengoff.glb"))
task.destination_path = ROOT + "/Geometry"
task.automated = True
task.save = True
task.replace_existing = True
ue.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
meshes = [assets.load_asset(path) for path in assets.list_assets(task.destination_path)]
meshes = [mesh for mesh in meshes if isinstance(mesh, ue.StaticMesh)]
assert len(meshes) == 1, f"Expected one city mesh, got {meshes}"
mesh = meshes[0]
mesh.get_editor_property("body_setup").set_editor_property(
    "collision_trace_flag", ue.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
assets.save_loaded_asset(mesh, False)

if assets.does_asset_exist(LEVEL):
    raise RuntimeError("The trial level already exists. Open it before rebuilding.")
template_mode = None
template_levels = [p for p in assets.list_assets("/Game") if p.endswith("/Lvl_ThirdPerson.Lvl_ThirdPerson")]
if template_levels:
    assert levels.load_level(template_levels[0].split(".")[0])
    world = ue.get_editor_subsystem(ue.UnrealEditorSubsystem).get_editor_world()
    template_mode = world.get_world_settings().get_editor_property("default_game_mode")
assert levels.new_level(LEVEL)
if template_mode:
    world = ue.get_editor_subsystem(ue.UnrealEditorSubsystem).get_editor_world()
    world.get_world_settings().set_editor_property("default_game_mode", template_mode)
city = actors.spawn_actor_from_class(ue.StaticMeshActor, ue.Vector(0, 0, 0))
city.static_mesh_component.set_static_mesh(mesh)
city.static_mesh_component.set_collision_profile_name("BlockAll")
city.set_actor_label("Dizengoff Square")
actors.spawn_actor_from_class(ue.PlayerStart, ue.Vector(0, 0, 130))
sun = actors.spawn_actor_from_class(ue.DirectionalLight, ue.Vector(0, 0, 1000), ue.Rotator(0, -50, 30))
sun.light_component.set_mobility(ue.ComponentMobility.MOVABLE)
sun.light_component.set_editor_property("atmosphere_sun_light", True)
actors.spawn_actor_from_class(ue.SkyAtmosphere, ue.Vector())
sky = actors.spawn_actor_from_class(ue.SkyLight, ue.Vector(0, 0, 200))
sky.light_component.set_mobility(ue.ComponentMobility.MOVABLE)
sky.light_component.set_editor_property("real_time_capture", True)
assert levels.save_current_level()
ue.log("DIZENGOFF_LEVEL_SAVED " + LEVEL)
Path(__file__).with_suffix(".complete").write_text(LEVEL, encoding="ascii")
