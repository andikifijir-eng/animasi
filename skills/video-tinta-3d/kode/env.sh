# source /d/stick3d/env.sh  — Windows env for Stick3D pack (all on D:)
export PATH="/d/stick3d/shim:$(ls -d /d/stick3d/bin/ffmpeg-*/bin 2>/dev/null | head -1):/d/stick3d/bin/whisper:$PATH"
export PLAYWRIGHT_BROWSERS_PATH='D:\stick3d\ms-playwright' TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'
export npm_config_cache='D:\stick3d\cache\npm' PIP_CACHE_DIR='D:\stick3d\cache\pip' PYTHONIOENCODING=utf-8
export BLENDER=/d/stick3d/blender/blender.exe
export B53="/d/stick3d/blender53/blender.exe"   # Blender 5.3.0 for the cartoon-kit (rick-style-short) pipeline
