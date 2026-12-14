import sys,glob,subprocess,os
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",20)
for id in sys.argv[1:]:
    step=float(os.environ.get("STEP","4"))
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{id}.mp4","-vf",f"fps=1/{step},scale=320:-1",f"tmp_{id}_%04d.jpg"],check=True)
    fs=sorted(glob.glob(f"tmp_{id}_*.jpg"))
    for p in range(0,len(fs),60):
        chunk=fs[p:p+60]; w,h=Image.open(chunk[0]).size
        sheet=Image.new("RGB",(w*10,h*6))
        for i,fn in enumerate(chunk):
            im=Image.open(fn); d=ImageDraw.Draw(im); t=(p+i)*step+step/2
            d.rectangle([0,0,70,24],fill="black"); d.text((3,1),f"{int(t//60)}:{t%60:04.1f}",fill="yellow",font=f)
            sheet.paste(im,((i%10)*w,(i//10)*h))
        sheet.save(f"sheet_{id}_{p//60}.jpg",quality=80)
    for fn in fs: os.remove(fn)
