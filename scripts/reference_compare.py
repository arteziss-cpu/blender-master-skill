"""Compare explicitly prepared silhouette masks; run image CLI inside Blender."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

def compare_masks(reference, render, width, height):
    if not isinstance(width,int) or not isinstance(height,int) or width<=0 or height<=0:
        raise ValueError("Positive integer mask dimensions required")
    n=width*height
    if len(reference)!=n or len(render)!=n:
        raise ValueError("Masks must have equal dimensions")
    def mask(values):
        if any(not isinstance(v,(int,float)) or not math.isfinite(v) or v not in (0,1) for v in values):
            raise ValueError("Masks must contain only finite 0/1 values")
        return [bool(v) for v in values]
    a,b=mask(reference),mask(render)
    def summary(m):
        indices=[i for i,v in enumerate(m) if v]
        if not indices:raise ValueError("Empty foreground silhouette")
        xs=[i%width for i in indices];ys=[i//width for i in indices]
        return {"area_pixels":len(indices),"bbox_pixels":[min(xs),min(ys),max(xs),max(ys)],
                "centroid_pixels":[sum(xs)/len(xs),sum(ys)/len(ys)],
                "row_widths_pixels":[sum(m[y*width:(y+1)*width]) for y in range(height)]}
    sa,sb=summary(a),summary(b)
    intersection=sum(x and y for x,y in zip(a,b))
    union=sum(x or y for x,y in zip(a,b))
    shift=math.dist(sa["centroid_pixels"],sb["centroid_pixels"])/math.hypot(width,height)
    return {"width":width,"height":height,"iou":intersection/union,
            "centroid_shift_fraction":shift,"reference":sa,"render":sb}

def assess(metrics,registered,min_iou):
    if min_iou is not None and (not isinstance(min_iou,(int,float)) or not math.isfinite(min_iou) or not 0<=min_iou<=1):
        raise ValueError("min_iou must be a finite value in [0,1]")
    if not registered or min_iou is None:return "UNVERIFIED"
    return "PASS" if metrics["iou"]>=min_iou else "FAIL"

def compare_images(reference,render,registration=None,min_iou=None,foreground="dark"):
    import bpy
    if foreground not in {"dark","light","alpha"}:raise ValueError("Explicit mask foreground required")
    paths=[Path(reference),Path(render)]
    hashes=[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
    images=[]
    try:
        for p in paths:images.append(bpy.data.images.load(str(p.resolve()),check_existing=False))
        if tuple(images[0].size)!=tuple(images[1].size):raise ValueError("Register masks to the same image size first")
        masks=[]
        for im in images:
            pixels=list(im.pixels);m=[]
            for i in range(0,len(pixels),4):
                rgb=pixels[i:i+3];alpha=pixels[i+3]
                if foreground=="alpha":inside=alpha>=0.5
                else:
                    if alpha<0.99:raise ValueError("RGB masks must be opaque; use alpha foreground for alpha masks")
                    if max(rgb)-min(rgb)>0.025 or not (max(rgb)<0.1 or min(rgb)>0.9):
                        raise ValueError("Use binary grayscale masks, not a beauty render or photograph")
                    inside=(sum(rgb)/3<0.5) if foreground=="dark" else (sum(rgb)/3>=0.5)
                m.append(int(inside))
            masks.append(m)
        result=compare_masks(masks[0],masks[1],int(images[0].size[0]),int(images[0].size[1]))
        r=registration or {}
        registered=(r.get("confirmed") is True and bool(r.get("notes")) and
                    bool(r.get("reference_view")) and r.get("reference_view")==r.get("render_view") and
                    r.get("reference_sha256")==hashes[0] and r.get("render_sha256")==hashes[1])
        result.update({"status":assess(result,registered,min_iou),"registration_verified":registered,
                       "reference_sha256":hashes[0],"render_sha256":hashes[1],"foreground":foreground,
                       "min_iou":min_iou,"scope":"silhouette only; interior, material and user acceptance remain unverified"})
        return result
    finally:
        for im in images:bpy.data.images.remove(im)

def main():
    args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference-mask",type=Path,required=True)
    p.add_argument("--render-mask",type=Path,required=True)
    p.add_argument("--registration",type=Path)
    p.add_argument("--foreground",choices=["dark","light","alpha"],required=True)
    p.add_argument("--min-iou",type=float)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(args)
    registration=json.loads(a.registration.read_text(encoding="utf-8")) if a.registration else None
    result=compare_images(a.reference_mask,a.render_mask,registration,a.min_iou,a.foreground)
    with a.output.open("x",encoding="utf-8") as f:json.dump(result,f,indent=2)
    print(json.dumps(result))
    return 1 if result["status"]=="FAIL" else 0
if __name__=="__main__":raise SystemExit(main())
