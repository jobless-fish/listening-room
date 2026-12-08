# Character sheet, ink style. Local coords per bust: 200 x 300.
import random
random.seed(5)
W,H=1056,792; INK="#0d0c0b"; PAPER="#efe9d8"; ACC="#e0bf2a"
n=[0]; defs=[]
def face(sh='r',rx=36,ry=48,brow=0,mouth=0,glasses=False,must=False,wr=0,cx=100,cy=104,jaw=0):
    n[0]+=1; cid=f"fc{n[0]}"
    defs.append(f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>')
    s=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{PAPER}" stroke="{INK}" stroke-width="3.2" filter="url(#ink)"/>'
    # hard shadow wedge
    wedge=f"{cx+4},{cy-ry-6} {cx+rx+8},{cy-ry-6} {cx+rx+8},{cy+ry+8} {cx+14},{cy+ry+8} {cx+4},{cy+24} {cx+16},{cy+8} {cx+2},{cy-6} {cx+10},{cy-22}"
    s+=f'<g clip-path="url(#{cid})"><polygon points="{wedge}" fill="{INK}"/></g>'
    ex=14; ey=cy-8
    # lit eye
    s+=f'<ellipse cx="{cx-ex}" cy="{ey}" rx="5.5" ry="3" fill="{INK}" filter="url(#ink)"/><line x1="{cx-ex-9}" y1="{ey-8+brow}" x2="{cx-ex+8}" y2="{ey-9-brow}" stroke="{INK}" stroke-width="3" stroke-linecap="round" filter="url(#ink)"/>'
    # shadow eye = white slit
    s+=f'<line x1="{cx+ex-5}" y1="{ey}" x2="{cx+ex+6}" y2="{ey-1}" stroke="{PAPER}" stroke-width="2.4" stroke-linecap="round"/>'
    s+=f'<path d="M{cx-2},{cy-4} L{cx-6},{cy+14} L{cx+2},{cy+15}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#ink)"/>'
    my=cy+30; s+=f'<path d="M{cx-12},{my} Q{cx},{my+mouth} {cx+12},{my}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" filter="url(#ink)"/>'
    if must: s+=f'<path d="M{cx-17},{my-6} Q{cx},{my-14} {cx+17},{my-6} Q{cx},{my-3} {cx-17},{my-6}" fill="{INK}" filter="url(#ink)"/>'
    if glasses: s+=f'<circle cx="{cx-ex}" cy="{ey}" r="10" fill="none" stroke="{INK}" stroke-width="2.6" filter="url(#ink)"/><circle cx="{cx+ex}" cy="{ey}" r="10" fill="none" stroke="{PAPER}" stroke-width="2.6" filter="url(#ink)"/><line x1="{cx-4}" y1="{ey}" x2="{cx+4}" y2="{ey}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(wr): s+=f'<path d="M{cx-26},{cy+8+i*7} q8,4 14,0" stroke="{INK}" stroke-width="1.6" fill="none"/>'
    return s
def neck(cx=100): return f'<path d="M{cx-14},140 L{cx-16},182 L{cx+16},182 L{cx+14},140 Z" fill="{PAPER}" stroke="{INK}" stroke-width="3" filter="url(#ink)"/><path d="M{cx+2},140 L{cx+14},140 L{cx+16},182 L{cx+2},175 Z" fill="{INK}"/>'
def body(col=INK,collar="v",w=92,y=176):
    s=f'<path d="M{100-w},300 Q{100-w+4},{y+10} {100-18},{y} L{100+18},{y} Q{100+w-4},{y+10} {100+w},300 Z" fill="{col}" stroke="{PAPER}" stroke-width="2.6" filter="url(#ink)"/>'
    if collar=="v": s+=f'<path d="M{100-18},{y} L100,{y+44} L{100+18},{y}" fill="{PAPER}" stroke="{INK}" stroke-width="2.6" filter="url(#ink)"/><path d="M100,{y+44} L100,300" stroke="{PAPER}" stroke-width="1.6"/>'
    return s
def hair(d,fill=INK): return f'<path d="{d}" fill="{fill}" stroke="{PAPER}" stroke-width="1.6" filter="url(#ink)"/>'
chars=[]
# ROSE: bob, headphones round neck, yellow micro-recorder
chars.append(("ROSE MARLOW","21 / student journalist","wry, stubborn. Brow always one notch raised.",
 body(INK,"v")+neck()+face('r',brow=3,mouth=-3)+
 hair("M58,108 Q52,42 100,36 Q148,42 142,108 L146,150 L124,138 L124,92 Q100,66 76,92 L76,138 L54,150 Z")+
 f'<path d="M60,186 Q100,224 140,186" fill="none" stroke="{PAPER}" stroke-width="7" stroke-linecap="round" filter="url(#ink)"/><circle cx="62" cy="188" r="9" fill="{INK}" stroke="{PAPER}" stroke-width="3"/><circle cx="138" cy="188" r="9" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>'+
 f'<rect x="138" y="236" width="34" height="52" rx="4" fill="{ACC}" stroke="{INK}" stroke-width="3" transform="rotate(-8 155 262)" filter="url(#ink)"/><circle cx="154" cy="252" r="7" fill="{INK}" transform="rotate(-8 155 262)"/>'))
# LILY: long hair, side part, yellow raincoat hood down, Walkman headphones
chars.append(("LILY MARLOW","18 / the quiet one","looks down and away. Notices small things.",
 f'<path d="M14,300 Q16,200 70,178 L130,178 Q184,200 186,300 Z" fill="{ACC}" stroke="{INK}" stroke-width="3.2" filter="url(#ink)"/><path d="M70,178 Q100,210 130,178" fill="{INK}"/><path d="M100,205 L100,300 M72,236 q-6,30 -2,60 M128,236 q6,30 2,60" stroke="{INK}" stroke-width="2.2" fill="none" filter="url(#ink)"/>'+
 neck()+face('l',brow=-2,mouth=1,rx=34)+
 hair("M56,112 Q50,34 100,32 Q150,34 144,112 L152,214 L126,214 L128,100 Q112,62 76,86 L74,214 L48,214 Z")+
 f'<path d="M54,112 Q54,28 100,28 Q146,28 146,112" fill="none" stroke="{PAPER}" stroke-width="5" filter="url(#ink)"/><circle cx="54" cy="116" r="11" fill="{INK}" stroke="{PAPER}" stroke-width="3.5"/><circle cx="146" cy="116" r="11" fill="{INK}" stroke="{PAPER}" stroke-width="3.5"/>'))
# HELEN: bun, high collar coat, half in shadow; small yellow brooch
chars.append(("HELEN HALE","40s -> 50s / stepmother","controlled, courteous, tired. Never raises her voice.",
 body(INK,None,100,176)+f'<path d="M72,176 L100,236 L128,176" fill="{PAPER}" stroke="{INK}" stroke-width="3" filter="url(#ink)"/><path d="M100,236 L100,300" stroke="{INK}" stroke-width="2"/>'+
 f'<path d="M72,176 L60,150 L80,176 Z M128,176 L140,150 L120,176 Z" fill="{INK}" stroke="{PAPER}" stroke-width="2.4"/>'+
 neck()+face('r',brow=0,mouth=0,rx=35,ry=50,wr=2)+
 hair("M62,102 Q58,40 100,36 Q142,40 138,102 Q134,76 100,70 Q66,76 62,102 Z")+
 f'<circle cx="100" cy="30" r="16" fill="{INK}" stroke="{PAPER}" stroke-width="2.4" filter="url(#ink)"/>'+
 f'<circle cx="124" cy="224" r="6" fill="{ACC}" stroke="{INK}" stroke-width="2.4"/>'))
# JACE: never shown; back view, canvas jacket, yellow key ring
chars.append(("JACE HALE","19 -> 27 / NEVER SEEN","drawn from behind only. Face is never shown in game.",
 f'<path d="M14,300 Q14,196 62,180 L138,180 Q186,196 186,300 Z" fill="{INK}" stroke="{PAPER}" stroke-width="3" filter="url(#ink)"/>'+
 f'<path d="M100,182 L100,300 M62,200 q-4,40 0,90 M138,200 q4,40 0,90 M70,180 q30,22 60,0" stroke="{PAPER}" stroke-width="2" fill="none" filter="url(#ink)"/>'+
 f'<path d="M64,112 Q60,40 100,36 Q140,40 136,112 L138,166 Q100,186 62,166 Z" fill="{INK}" stroke="{PAPER}" stroke-width="2.6" filter="url(#ink)"/>'+
 f'<path d="M78,60 q22,-10 44,0 M72,86 q28,-8 56,0 M70,112 q30,-8 60,0" stroke="{PAPER}" stroke-width="1.6" fill="none" filter="url(#ink)"/>'+
 f'<circle cx="150" cy="268" r="9" fill="none" stroke="{ACC}" stroke-width="4"/><path d="M150,277 L148,296 M142,282 L156,284" stroke="{ACC}" stroke-width="3.4" stroke-linecap="round"/>'))
# RICHARD: glasses, receding hair, overcoat, tired
chars.append(("RICHARD MARLOW","father / offstage, stroke 1997","believed the paper put in front of him.",
 body(INK,"v",96)+f'<path d="M82,176 L100,206 L118,176 L100,170 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/><path d="M100,206 L92,300 L108,300 Z" fill="{INK}" stroke="{PAPER}" stroke-width="2"/>'+
 neck()+face('r',brow=-3,mouth=-4,glasses=True,wr=3,rx=36,ry=49)+
 hair("M64,92 Q66,56 88,52 Q80,70 76,96 Z M136,92 Q134,56 112,52 Q120,70 124,96 Z")))
# PETE: heavy, mustache, cardigan, yellow pencil behind ear
chars.append(("PETE LUND","retired reporter / phone only","warm, evasive, guilty. One phone call.",
 body(INK,None,104,172)+f'<path d="M70,176 L100,300 L130,176" fill="{PAPER}" stroke="{INK}" stroke-width="3"/><path d="M100,176 L100,300" stroke="{INK}" stroke-width="2"/>'+
 neck()+face('r',brow=-1,mouth=-1,glasses=True,must=True,wr=2,rx=42,ry=48)+
 hair("M60,84 Q70,52 100,48 Q132,52 140,84 Q126,70 100,68 Q74,70 60,84 Z")+
 f'<rect x="132" y="82" width="6" height="40" fill="{ACC}" stroke="{INK}" stroke-width="2.4" transform="rotate(14 135 100)"/>'))
# DANA: short curly hair, big coat, cassette deck
chars.append(("DANA ORTIZ","producer, 1996 / tapes and a box","started the work, was stopped by a letter.",
 body(INK,"v",100)+neck()+face('l',brow=2,mouth=-1,rx=34)+
 hair("M60,100 Q40,60 62,40 Q70,24 100,26 Q130,24 138,40 Q160,60 140,100 Q132,70 100,66 Q68,70 60,100 Z M72,34 q-14,6 -10,20 M126,32 q16,4 12,22")+
 f'<rect x="20" y="248" width="76" height="46" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="3" filter="url(#ink)"/><circle cx="40" cy="268" r="9" fill="{INK}"/><circle cx="76" cy="268" r="9" fill="{INK}"/><rect x="52" y="262" width="12" height="10" fill="{ACC}"/>'))
# PRODUCER: unnamed, hands + recorder only
chars.append(("THE PRODUCER","you / unnamed, no pronouns","never shown. Only hands, a recorder, a notebook.",
 f'<path d="M30,300 Q40,236 100,224 Q160,236 170,300 Z" fill="{INK}" stroke="{PAPER}" stroke-width="3" filter="url(#ink)"/>'+
 f'<rect x="64" y="130" width="72" height="96" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="3.4" filter="url(#ink)"/><rect x="74" y="142" width="52" height="30" fill="{INK}"/><circle cx="84" cy="196" r="9" fill="{INK}"/><circle cx="116" cy="196" r="9" fill="{ACC}" stroke="{INK}" stroke-width="2.4"/>'+
 f'<path d="M64,224 Q50,236 54,262 L80,262 Q84,240 90,226 Z M136,224 Q150,236 146,262 L120,262 Q116,240 110,226 Z" fill="{PAPER}" stroke="{INK}" stroke-width="3" filter="url(#ink)"/>'))
cells=[]; cw,ch=264,396
ACCS=["#c8372d","#e0bf2a","#2fa59b","#d9702a","#5b7fb5","#c8372d","#2fa59b","#e0bf2a"]
import textwrap
for i,(nm,sub,note,art) in enumerate(chars):
    art=art.replace(ACC,ACCS[i])
    cx=(i%4)*cw; cy=(i//4)*ch
    cells.append(f'<g transform="translate({cx},{cy})"><rect x="6" y="6" width="{cw-12}" height="{ch-12}" fill="{INK}" stroke="{PAPER}" stroke-width="2"/>'
      f'<g transform="translate(32,12) scale(1.0)">{art}</g>'
      f'<text x="16" y="{ch-64}" font-family="Courier New,monospace" font-size="18" font-weight="bold" fill="{PAPER}">{nm}</text>'
      f'<text x="16" y="{ch-46}" font-family="Courier New,monospace" font-size="11" fill="{PAPER}" fill-opacity=".85">{sub}</text>'
      +"".join(f'<text x="16" y="{ch-24+k*12}" font-family="Courier New,monospace" font-size="10" fill="{ACCS[i]}">{t}</text>' for k,t in enumerate(textwrap.wrap(note,36)[:2]))+'</g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>
<filter id="ink" x="-8%" y="-8%" width="116%" height="116%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="6" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 0.05  0 0 0 0 0.04  0 0 0 0 0.03  0 0 0 -2.2 1.2"/></filter>
{"".join(defs)}</defs><rect width="{W}" height="{H}" fill="{INK}"/>{"".join(cells)}<rect width="{W}" height="{H}" fill="#fff" filter="url(#grain)" opacity=".3"/></svg>'''
open("test/cast_sheet.svg","w").write(svg); print(len(svg))
