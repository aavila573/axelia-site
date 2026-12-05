from PIL import Image
import os
base = r"C:\Users\alexa\axelia-site\campanas\inmobiliaria_05dic"
plan = [
    ("feed.png",  r"C:\Users\alexa\axelia-site\piezas\red-feed-05dic-inmobiliarias.jpg"),
    ("estado.png", r"C:\Users\alexa\axelia-site\piezas\red-estado-05dic-inmobiliarias.jpg"),
]
for src, dst in plan:
    im = Image.open(os.path.join(base, src)).convert("RGB")
    im.save(dst, "JPEG", quality=92, optimize=True, progressive=True)
    print(dst, im.size, os.path.getsize(dst))
