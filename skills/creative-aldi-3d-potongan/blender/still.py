# blender -b kulkas.blend -P still.py -- out_dir detik1,detik2,... [skala%] [sampel]
import bpy, sys, os, time
a = sys.argv[sys.argv.index("--") + 1:]
out, ts = os.path.abspath(a[0]), [float(x) for x in a[1].split(",")]
pct = int(a[2]) if len(a) > 2 else 50
smp = int(a[3]) if len(a) > 3 else 16
sc = bpy.context.scene
sc.render.resolution_percentage = pct
sc.eevee.taa_render_samples = smp
sc.render.use_overwrite = True
os.makedirs(out, exist_ok=True)
for t in ts:
    f = int(round(t * 30)); sc.frame_set(f)
    sc.render.filepath = os.path.join(out, f"t{t:06.2f}")
    t0 = time.time(); bpy.ops.render.render(write_still=True); print(f"FRAME {t} {time.time()-t0:.1f}s", flush=True)
