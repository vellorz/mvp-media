# clip.sh BLEND OUT.mp4 A B PCT SPP : four parallel parts, one low-res clip
cd /home/user/j/v2; P=/home/user/bv/bin/python; D=/tmp/clip_$$; mkdir -p $D
for i in 0 1 2 3; do $P - "$1" $D $3 $4 $5 $6 $i > $D/log$i 2>&1 <<'PY' &
import bpy, sys
src,d,a,b,pct,spp,i=sys.argv[1:8]; a,b,i=int(a),int(b),int(i)
bpy.ops.wm.open_mainfile(filepath=src); s=bpy.context.scene; s.render.resolution_percentage=int(pct); s.cycles.samples=int(spp); s.cycles.use_light_tree=False; s.render.use_persistent_data=True; s.render.image_settings.file_format='JPEG'; s.render.use_motion_blur=False; s.render.threads_mode='FIXED'; s.render.threads=1
for f in range(a+i,b+1,4):
    s.frame_set(f); s.render.filepath='%s/%04d.jpg'%(d,f); bpy.ops.render.render(write_still=True)
PY
done; wait
FF=$(which ffmpeg || /home/user/bv/bin/python -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())"); $FF -y -loglevel error -framerate 30 -start_number $3 -i $D/%04d.jpg -c:v libx264 -crf 18 -pix_fmt yuv420p -vf "pad=ceil(iw/2)*2:ceil(ih/2)*2" $2; ls $D/*.jpg | wc -l; rm -rf /tmp/clipframes; mv $D /tmp/clipframes
