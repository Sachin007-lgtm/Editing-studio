"""Title-card cut-outs for this episode, used by  python tools/trace_cut.py [name ...]  -> brand/card/<name>.png
T: photo name (research/photos/img/<name>.jpg) -> outline traced by hand, in coordinates of the photo scaled to 1200 px wide.
   Trace on a gridded copy of the photo; 30-60 points around the car is enough. Automatic background removal fails on cars.
MATTED: name -> extra solid ellipses (x0,y0,x1,y1) for subjects already cut out by the HyperFrames matte tool into brand/cut/<name>.png
Cut-outs land in brand/card/ and every later episode can reuse them."""
T = {
}

MATTED = {}
