#!/usr/bin/env python3
"""MAISEYLOAD booklet art: wordmark, motifs and cover as editable SVG (+ PNG previews).
  python3 make.py OUTDIR
Everything is drawn from glyphs.py and the shapes below: no ROMs, no third-party art."""
import sys, os
from glyphs import G
# Palette: named from the release disk's look (blue listing, sunbeam light). Hex for screen,
# a print note lives in PALETTE.md.
P = dict(night='#1f1a4a', listing='#352879', beam='#6c5eb5', light='#c8c0f0', paper='#f4f1e8',
         ink='#17142e', led='#d0402a', crust='#8a6a3a')

def text_rects(s, x0, y0, px, color, track=1):
    out=[]; x=x0
    for ch in s:
        rows=G[ch]
        for r,row in enumerate(rows):
            for c,v in enumerate(row):
                if v=='#': out.append(f'<rect x="{x+c*px}" y="{y0+r*px}" width="{px}" height="{px}" fill="{color}"/>')
        x+= (8+track)*px
    return out, x-x0-track*px

def svg(w,h,body,unit='px'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}{unit}" height="{h}{unit}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">\n'+'\n'.join(body)+'\n</svg>\n'

def wordmark(px=4, color=P['ink'], sub=True):
    a,w1=text_rects('MAISEYLOAD',0,0,px,color)
    body=a; h=8*px
    if sub:
        b,w2=text_rects('/TCM',w1+px*3,0,px,P['beam'])
        body+=b; w=w1+px*3+w2
    else: w=w1
    return body,w,h

def sunbeam(w,h,cell,color,x0=0,y0=0,slope=0.6,width=0.32):
    """A dithered diagonal band of light (checker cells), the release directory's motif, redrawn."""
    out=[]
    for j in range(int(h/cell)):
        for i in range(int(w/cell)):
            u=(i*cell)/w; v=(j*cell)/h
            d=v-(slope*u)            # distance from the beam's axis, from the top-left
            if 0<d<width and (i+j)%2==0:
                out.append(f'<rect x="{x0+i*cell}" y="{y0+j*cell}" width="{cell}" height="{cell}" fill="{color}"/>')
            elif width<=d<width+0.04 and (i+j)%4==0:
                out.append(f'<rect x="{x0+i*cell}" y="{y0+j*cell}" width="{cell}" height="{cell}" fill="{color}"/>')
    return out

DRIVE = ["################################",
         "#..............................#",
         "#..............................#",
         "#.....####################.....#",
         "#.....#..................#.....#",
         "#.....####################.....#",
         "#..............................#",
         "#..##.....................####.#",
         "#..##.....................#..#.#",
         "#.........................####.#",
         "################################"]
def drive(px, x0, y0, body=P['paper'], line=P['ink'], led=P['led']):
    """A drive front, pixel-drawn: slot, lever, and the LED (lit: it's loading)."""
    out=[f'<rect x="{x0}" y="{y0}" width="{32*px}" height="{11*px}" fill="{body}"/>']
    for r,row in enumerate(DRIVE):
        for c,v in enumerate(row):
            if v=='#':
                col = led if (r in (7,8) and c in (3,4)) else line
                out.append(f'<rect x="{x0+c*px}" y="{y0+r*px}" width="{px}" height="{px}" fill="{col}"/>')
    return out

CAT = ["#.....#.",
       "##...##.",
       "#######.",
       "#.##.##.",
       "#######.",
       ".#####..",]
def cat(px, x0, y0, color):
    """An awake cat: ears up, eyes open (two gaps), peeking over an edge. Never asleep."""
    out=[]
    for r,row in enumerate(CAT):
        for c,v in enumerate(row):
            if v=='#': out.append(f'<rect x="{x0+c*px}" y="{y0+r*px}" width="{px}" height="{px}" fill="{color}"/>')
    return out

def cover():
    W,H=148*4,210*4                      # A5 at 4 units per mm
    b=[f'<rect width="{W}" height="{H}" fill="{P["night"]}"/>']
    b+=sunbeam(W,H,8,P['beam'],slope=1.05,width=0.30)
    px=5
    wm,ww=text_rects('MAISEYLOAD',0,0,px,P['light'])
    x=(W-ww)//2; y=int(H*0.60)
    b.append(f'<g transform="translate({x},{y})">'); b+=wm; b.append('</g>')
    tc,tw=text_rects('/TCM',0,0,3,P['light'])
    b.append(f'<g transform="translate({x+ww-tw},{y+12*px})">'); b+=tc; b.append('</g>')
    # an awake cat peeks over the top of the last letter, in the light
    b+=cat(4, x+ww-8*4-2*px, y-6*4, P['light'])
    b+=drive(4, (W-32*4)//2, int(H*0.80))
    # no subtitle: it is owner text, held (2026-12-20)
    return svg(W,H,b)

if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    wm,w,h=wordmark(px=8)
    open(os.path.join(out,'wordmark.svg'),'w').write(svg(w,h,wm))
    wm,w,h=wordmark(px=8,color=P['light'])
    open(os.path.join(out,'wordmark-light.svg'),'w').write(svg(w,h,[f'<rect width="{w}" height="{h}" fill="{P["night"]}"/>']+wm))
    open(os.path.join(out,'motif-sunbeam.svg'),'w').write(svg(400,200,[f'<rect width="400" height="200" fill="{P["night"]}"/>']+sunbeam(400,200,8,P['beam'])))
    open(os.path.join(out,'motif-drive.svg'),'w').write(svg(32*8,11*8,drive(8,0,0)))
    open(os.path.join(out,'motif-cat.svg'),'w').write(svg(8*8,6*8,cat(8,0,0,P['ink'])))
    open(os.path.join(out,'cover-a5.svg'),'w').write(cover())
    print('ok')
