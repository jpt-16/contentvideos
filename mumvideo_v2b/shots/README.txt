Rendered shots (Blender/Cycles, silent, 1080x1920, 30 fps, h264 crf18):
  shot_01_hook.mp4    90 frames  (complete)
  shot_02_cutout.mp4 150 frames  (complete)
NOT rendered: shots 3-7 (stopped on request). Their Blender scripts are in src/ (shot_03 ... shot_07).
Run: python3 src/shot_0X_*.py -- --out build/shot_0X/ --scale 50 --samples 8   (needs: pip install bpy)
