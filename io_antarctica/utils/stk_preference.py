import bpy, pathlib
from . import stk_utils

# ======== PREFERENCES ========
class StkPanelAddonPreferences(bpy.types.AddonPreferences):
    """if bpy.app.version < (4, 2, 0):
        bl_idname = str(pathlib.Path(__file__).parent.parent.name)
    else:
        bl_idname = str(__package__.partition('.')[0])"""
    bl_idname = stk_utils.get_preference()

    stk_assets_path: bpy.props.StringProperty(
            name="Assets (data) path",
            subtype='DIR_PATH',
            )

    stk_delete_old_files_on_export: bpy.props.BoolProperty(
            name="Delete all old files when exporting a track in a folder (*.spm)",
            default = False
            )

    stk_export_images: bpy.props.BoolProperty(
            name="Copy texture files when exporting a kart, track, or library node",
            default = False
            )

    stk_check_tex_analyse: bpy.props.BoolProperty(
        name="Analyse Folder Texture",
        description="enable texture folder analysis",
        default=False
    )

    stk_tex_analyse: bpy.props.StringProperty(
        name="STK Texture (data) path",
        subtype='DIR_PATH',
        description="Check Your Folder Texture in stk-media-repo or stk-assets for the copy texture analyse",
    )

    def draw(self, context):
        layout = self.layout
        layout.label(text="The data folder contains folders named 'karts', 'tracks', 'textures', etc.")
        layout.prop(self, "stk_assets_path")
        layout.prop(self, "stk_tex_analyse")
        layout.prop(self, "stk_delete_old_files_on_export")
        layout.prop(self, "stk_export_images")
        layout.prop(self, "stk_check_tex_analyse")