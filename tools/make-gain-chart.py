# Prints the gain chart of index.html: the gains of the five wavelet scales,
# from the formula in src/wavelet.c of the plug-in.
import math
F='font-family="Verdana, DejaVu Sans, sans-serif"'
rows=[(0.0,'radius 0'),(0.5,'radius 0.5 (default)'),(2.0,'radius 2')]
W=460; RH=104; top=24
o=[f'<svg viewBox="0 0 {W} {top+RH*3+26}" role="img" aria-labelledby="gain-title">',
 '<title id="gain-title">How much each of the five scales is amplified at amount 1, for radius 0, 0.5 and 2</title>']
for k in range(5):
    o.append(f'<text x="{150+k*60+20}" y="16" {F} font-size="11" fill="#6f685c" text-anchor="middle">scale {k+1}</text>')
for j,(r,lab) in enumerate(rows):
    y0=top+RH*j+RH-14
    o.append(f'<text x="8" y="{y0-30}" {F} font-size="12" fill="#3b372f">{lab}</text>')
    o.append(f'<line x1="140" y1="{y0}" x2="{W-6}" y2="{y0}" stroke="#d8c380"/>')
    o.append(f'<line x1="140" y1="{y0-36}" x2="{W-6}" y2="{y0-36}" stroke="#8a7f6e" stroke-dasharray="3 3"/>')
    for k in range(5):
        g=1*math.exp(-(k-r)**2/1.5)+1
        h=36*g
        x=150+k*60
        o.append(f'<rect x="{x}" y="{y0-h:.1f}" width="40" height="{h:.1f}" fill="#8a3510" fill-opacity="{0.35+0.6*(g-1):.2f}"/>')
        o.append(f'<text x="{x+20}" y="{y0-h-4:.1f}" {F} font-size="10" fill="#3b372f" text-anchor="middle">{g:.2f}</text>')
o.append(f'<text x="140" y="{top+RH*3+16}" {F} font-size="10.5" fill="#6f685c">dashed line: 1.00, unchanged. Scale 1 is the finest detail.</text>')
o.append('</svg>')
print('\n'.join(o))
