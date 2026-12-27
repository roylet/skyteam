# Builds every file of the Tandem console and its storage tray. Usage: python3 generate.py <project folder>
import os,sys,math
P=sys.argv[1]
SAGE,CREAM,BLUE,GOLD='#7f9c8a','#efe6d0','#2f5fa8','#e58a1f'
def w(n,t): open(os.path.join(P,n+'.txt'),'w').write(t.strip()+'\n')
PITCH=50/3; Y=lambda k: 41+k*PITCH
PRINT='  made by print(walls: 3, infill: 20{x})\n  or made by print(process: "SLS"), material "PA12"\n'
def pts(l): return '['+', '.join(f'[{x:.3f} mm, {y:.3f} mm]' for x,y in l)+']'
H=18.4                     # underside of the deck above the table
OX,IX,LX,TX,FX=50,24.5,68.5,78.2,14
CX=57.3; IN,OUT=31,83.6    # the track strips run between IN and OUT
YB=207; YE=243; YC=186     # corner cutouts start, back edge, horizon centre
gear=[(-OX,Y(k)) for k in(2,4,6)]; flap=[(OX,Y(k)) for k in(0,2,4,6)]
brake=[(-IX,Y(k)) for k in(1,3,5)]; focus=[(IX,Y(k)) for k in(1,3,5)]
AX=[(-60,183),(60,183)]
front=[(-OX,FX),(-IX,FX),(IX,FX),(OX,FX),(75,FX)]
pads=gear+flap+brake+focus+AX+front
sw=[(-TX,y) for _,y in gear]+[(TX,y) for _,y in flap]+[(-TX,y) for _,y in brake]
lamps=[(-LX,Y(k)) for k in(1,2,3,4,5,6)]+[(LX,Y(k)) for k in(0,2,4,6)]+[(0,Y(k)) for k in(4,2,0)]
POSTY=(28.5,66,116,200); case=[(sx*85.2,y) for sx in(-1,1) for y in POSTY]+[(0,238)]
LB,RB,SB=Y(3.5),Y(3),Y(2)
bar=[(-LX,45.4),(-LX,153.3),(LX,28.7),(LX,153.3)]
spine=[(0,28.7),(0,122.5)]
BZ=[(0,-49.5),(-44,-22),(44,-22)]
ARC=[(-36.466,6.266,279.75),(-36.289,-7.218,258.75),(-31.292,-19.744,237.75),(-22.138,-29.646,216.75),(-10.043,-35.611,195.75),(3.386,-36.845,174.75),(16.365,-33.184,153.75),(27.17,-25.116,132.75),(34.366,-13.711,111.75),(36.997,-0.484,90.75),(34.713,12.806,69.75)]
abszc=[(x,YC+y) for x,y,_ in ARC]; bzs=[(x,YC+y) for x,y in BZ]
# The plan is a T: the back corners are left out so the track strips show there.
def tee(i=0): return f'rect({176-2*i} mm, {YB-2*i} mm, center: [0, {YB/2} mm], corner: {5-i*.6:.1f} mm) + rect({2*(IN-i)} mm, {YE-60-i} mm, center: [0, {(YE-i+60)/2} mm], corner: 2 mm)'
common='''  param die = 16 mm in 14..16.5 mm "Dice size"
  let pocket_w = die + 3 mm
'''
def simple(n,t,col,body,mat='PLA',how=None):
    w(n+'.part',f'partdown 3\npart "{t}" {{\n  material "{mat}"\n  color "{col}"\n'+(how or PRINT.format(x=''))+body.strip('\n')+'\n  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}')
BED='\n  frame print_bed = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])'
simple('lens','Lamp lens',"#f7f7f2",'''
  // Print in clear or natural filament. The flange sits under the deck.
  sketch flange_plan on xy { outline = circle(d: 7.2 mm) }
  flange = extrude(flange_plan, 0.9 mm)
  sketch lens_plan on flange.top { outline = circle(d: 4.9 mm) }
  lens = extrude(lens_plan, 2.8 mm)
  crown = fillet(edges(lens.end), 0.7 mm)'''+BED,mat='PETG')

BM=lambda p:f'  made by print(walls: 3, infill: 25, multicolor: true, piece: "{p}")\n  or made by print(process: "SLS"), material "PA12"\n'
simple('deck','Deck',SAGE,common+f'''  param thick = 3 mm in 2.4..4 mm "Deck thickness"
  sketch plan on xy {{
    panel = {tee()}
    // rough: a 1/4 inch toggle bush. Check the one bought.
    toggles = repeat(circle(d: 6.5 mm), at: {pts(sw)})
    lamps = repeat(circle(d: 5.2 mm), at: {pts(lamps+abszc)})
    screws = repeat(circle(d: 3.4 mm), at: {pts(case+bar+spine+bzs)})
    pivot = circle(d: 3.4 mm, center: [0, {YC} mm])
    outline = panel - toggles - lamps - screws - pivot
  }}
  deck = extrude(plan, thick)
  // Shallow seats locate the coloured tiles and the horizon.
  sketch seat_plan on xy(thick) {{ seats = repeat(rect(pocket_w, pocket_w, corner: 1.5 mm), at: {pts(pads)}) + circle(r: 31.3 mm, center: [0, {YC} mm]) }}
  seats = cut(seat_plan, depth: 1.2 mm)
  // Lens flanges sit in these from below.
  sketch flange_plan on xy(1 mm) {{ flanges = repeat(circle(d: 7.6 mm), at: {pts(lamps+abszc)}) }}
  flange_seats = cut(flange_plan, depth: 1 mm)''',how=BM('panel'))
def label(n,s,x,y,h): return f'    {n} = text("{s}", height: {h} mm, font: bold, at: [{x} mm, {y} mm], align: center)\n'
W=[('POSITION',-58,198.6,3.2),('ALTITUDE',58,198.6,3.2),('REROLL',0,222.4,2.6),('TANDEM',0,12.4,3.6),('BRAKES',0,127,2.4),('+/-1',-74.5,26,2.8),('POWER',0,3.2,2.6)]+[(str(n),0,Y(6.5-n)-(4 if n==2 else 2.2),4.4) for n in range(2,7)]
words=''.join(label(f'w{i}',*a) for i,a in enumerate(W))
coffee=[(-75,14),(-50.5,37),(-27,35.9)]; reroll=[(-18.4,230.4),(18.4,230.4)]
simple('trim','Trim',CREAM,common+f'''  // rough: token sizes are guesses. Measure yours.
  param coffee_d = 16.5 mm in 12..17 mm "Coffee token spot"
  param reroll_d = 21 mm in 12..21.4 mm "Reroll token spot"
  // Everything here stands above the deck, so one filament change makes it.
  sketch rims_plan on xy {{ rims = repeat(rect(pocket_w + 3.4 mm, pocket_w + 3.4 mm, corner: 3 mm), at: {pts(pads)}) - repeat(rect(pocket_w, pocket_w, corner: 1.5 mm), at: {pts(pads)}) }}
  rims = extrude(rims_plan, 2 mm)
  sketch marks_plan on xy {{
{words}    spine = rect(14.4 mm, 83.6 mm, center: [0, 76.8 mm], corner: 3.6 mm) - rect(12.4 mm, 81.6 mm, center: [0, 76.8 mm], corner: 2.6 mm)
    arrows = repeat(polygon([[-3 mm, 2 mm], [3 mm, 2 mm], [0, -2.4 mm]]), at: {pts([(OX,Y(k)) for k in(1,3,5)]+[(-IX,Y(k)) for k in(2,4)])})
    traces = repeat(rect(27 mm, 1.2 mm), at: {pts([(-50.4,Y(k)) for k in(1,3,5)])})
    nests = repeat(circle(d: coffee_d + 2.4 mm) - circle(d: coffee_d), at: {pts(coffee)}) + repeat(circle(d: reroll_d + 2 mm) - circle(d: reroll_d), at: {pts(reroll)})
    now = repeat(polygon([[-3.6 mm, 0], [3.6 mm, 0], [0, 3.4 mm]]), at: [[-58 mm, 202.8 mm], [58 mm, 202.8 mm]])
    marks = spine + arrows + traces + nests + now + {' + '.join(f'w{i}' for i in range(len(W)))}
  }}
  marks = extrude(marks_plan, 1 mm)''',how=BM('panel'))
def tile(name,title,col,big,small):
    if small: txt=f'    big = text("{big}", height: {3.1 if big=="THRUST" else 4.4 if small=="MUST" else 6.4} mm, font: bold, at: [0, -1.2 mm], align: center)\n    small = text("{small}", height: 3 mm, font: bold, at: [0, -6.4 mm], align: center)\n    label = big + small'
    else: txt=f'    label = text("{big}", height: {3.1 if big=="THRUST" else 3.8} mm, font: bold, at: [0, -1.8 mm], align: center)'
    w(name+'.part',f'''
partdown 3
part "{title}" {{
  material "PLA"
  color "{col}"
  made by print(walls: 3, infill: 100)
  or made by print(process: "SLS"), material "PA12"
  param die = 16 mm in 14..17 mm "Dice size"
  let width = die + 2.6 mm
  sketch plan on xy {{ outline = rect(width, width, corner: 1.3 mm) }}
  tile = extrude(plan, 2.2 mm)
  // Cut down to the first filament, so the label shows in cream after one colour change.
  sketch label_plan on tile.top {{
{txt}
  }}
  label = cut(label_plan, depth: 0.6 mm)
  color label.floor "{BLUE if col==CREAM else CREAM}"
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame print_bed = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])
}}''')

T=[]
def tl(n,t,c,b,s,p): tile(n,t,c,b,s); T.append((n,p))
tl('p_axis','Pilot tilt tile',BLUE,'TILT','MUST',[AX[0]]); tl('p_thrust','Pilot thrust tile',BLUE,'THRUST','MUST',[front[1]]); tl('p_radio','Pilot radio tile',BLUE,'RADIO','',[front[0]])
for k,b in((6,'1/2'),(4,'3/4'),(2,'5/6')): tl('p_gear'+b.replace('/',''),f'Gear tile {b}',BLUE,b,'GEAR',[(-OX,Y(k))])
for k,b in((5,'2'),(3,'4'),(1,'6')): tl('p_brake'+b,f'Brake tile {b}',BLUE,b,'BRAKE',[(-IX,Y(k))])
tl('c_axis','Copilot tilt tile',GOLD,'TILT','MUST',[AX[1]]); tl('c_thrust','Copilot thrust tile',GOLD,'THRUST','MUST',[front[2]]); tl('c_radio','Copilot radio tile',GOLD,'RADIO','',front[3:])
for k,b in((6,'1/2'),(4,'2/3'),(2,'4/5'),(0,'5/6')): tl('c_flap'+b.replace('/',''),f'Flap tile {b}',GOLD,b,'FLAPS',[(OX,Y(k))])
tl('focus','Focus tile',CREAM,'FOCUS','',focus)
simple('case','Case',SAGE,f'''
  param height = {H} mm in 18..24 mm "Case height under the deck"
  // The two track strips slide on the table, through the gaps on either side of the middle.
  sketch floor_plan on xy {{ floor = rect({2*IN} mm, {YE} mm, center: [0, {YE/2} mm], corner: 2 mm) + repeat(rect({88-OUT:.1f} mm, {YB} mm, corner: 2 mm), at: [[{-(88+OUT)/2} mm, {YB/2} mm], [{(88+OUT)/2} mm, {YB/2} mm]]) + rect(172 mm, 5 mm, center: [0, 2.5 mm], corner: 2 mm) }}
  floor = extrude(floor_plan, 1.6 mm)
  sketch wall_plan on xy {{
    ring = ({tee()}) - ({tee(2.4)})
    gaps = repeat(rect({OUT-IN:.1f} mm, 12 mm), at: [[{-CX} mm, {YB} mm], [{CX} mm, {YB} mm]])
    walls = ring - gaps
  }}
  walls = extrude(wall_plan, height)
  // Ledges carry the two lane covers above the strips.
  sketch ledge_plan on xy {{ ledges = repeat(rect(3 mm, {YE-4} mm), at: [[{-IN+1.5} mm, {YE/2} mm], [{IN-1.5} mm, {YE/2} mm]]) + repeat(rect({88-OUT-.6:.1f} mm, {YB-6} mm), at: [[{-(88+OUT-.6)/2} mm, {YB/2} mm], [{(88+OUT-.6)/2} mm, {YB/2} mm]]) + rect(168 mm, 3 mm, center: [0, 3.5 mm]) }}
  ledges = extrude(ledge_plan, 2.8 mm)
  // Posts take the deck screws, which cut their own thread in the 2.7 mm holes.
  sketch post_plan on xy(2.6 mm) {{ posts = repeat(rect(6 mm, 6 mm, corner: 1 mm), at: {pts([(sx*85.6,y) for sx in(-1,1) for y in POSTY])}) & rect(175 mm, 300 mm, center: [0, 100 mm]) - rect({2*82.6:.1f} mm, 300 mm, center: [0, 100 mm]) }}
  posts = extrude(post_plan, height - 2.6 mm)
  sketch rest_plan on xy {{ rests = circle(d: 7 mm, center: [0, 238 mm]) + repeat(circle(d: 6 mm), at: [[-24 mm, 74 mm], [24 mm, 74 mm], [-24 mm, 124 mm], [24 mm, 124 mm]]) }}
  rests = extrude(rest_plan, height)
  // A thicker floor surrounds the battery hatch.
  sketch pad_plan on xy {{ pad = rect(57 mm, 60.6 mm, center: [0, 211.3 mm]) + repeat(rect(3 mm, 60.6 mm), at: [[-27.5 mm, 211.3 mm], [27.5 mm, 211.3 mm]]) }}
  pad = extrude(pad_plan, 3.4 mm)
  sketch boss_plan on xy {{ bosses = repeat(circle(d: 7 mm), at: [[-20 mm, 235.4 mm], [20 mm, 188 mm]]) }}
  bosses = extrude(boss_plan, 9 mm)
  sketch opening_plan on xy {{ opening = rect(52 mm, 39.6 mm, center: [0, 211.7 mm], corner: 1 mm) }}
  opening = cut(opening_plan)
  sketch rebate_plan on xy(2.1 mm) {{ rebate = rect(56.4 mm, 55 mm, center: [0, 211.5 mm], corner: 2 mm) }}
  rebate = cut(rebate_plan, depth: 2.1 mm)
  sketch boss_hole_plan on xy(8 mm) {{ holes = repeat(circle(d: 2.7 mm), at: [[-20 mm, 235.4 mm], [20 mm, 188 mm]]) }}
  boss_holes = cut(boss_hole_plan, depth: 8 mm)
  sketch post_hole_plan on xy(height) {{ holes = repeat(circle(d: 2.7 mm), at: {pts(case)}) }}
  post_holes = cut(post_hole_plan, depth: 11 mm)
  // Blocks hold the Nano up so that its pins hang free, with its USB socket at the front.
  sketch nano_plan on xy {{ blocks = rect(20 mm, 2.6 mm, center: [3 mm, 3.4 mm]) + rect(20 mm, 3 mm, center: [3 mm, 47.4 mm]) }}
  nano_blocks = extrude(nano_plan, 4.6 mm)
  sketch nano_stop_plan on xy {{ stops = rect(20 mm, 1.6 mm, center: [3 mm, 49.7 mm]) }}
  nano_stops = extrude(nano_stop_plan, 5.8 mm)
  sketch usb_plan on xz {{ port = rect(12 mm, 7.4 mm, center: [3 mm, 8.1 mm], corner: 1.2 mm) }}
  usb_port = cut(usb_plan, depth: 6 mm, both: true)
  // rough: 12 mm barrels. The two power keys turn in the front edge.
  sketch key_plan on xz {{ keys = repeat(circle(d: 12.2 mm), at: [[-23 mm, 9.2 mm], [23 mm, 9.2 mm]]) }}
  key_holes = cut(key_plan, depth: 6 mm, both: true)
  sketch key_room_plan on xz(-2.4 mm) {{ rooms = repeat(rect(16 mm, 15.4 mm, center: [0, 0.6 mm]), at: [[-23 mm, 9.2 mm], [23 mm, 9.2 mm]]) }}
  key_rooms = cut(key_room_plan, depth: 5 mm)''')
for sd,nm in((1,'right'),(-1,'left')):
    B2=lambda x0,x1,y0,y1: f'rect({x1-x0:.1f} mm, {y1-y0:.1f} mm, center: [{sd*(x0+x1)/2:.2f} mm, {(y0+y1)/2:.2f} mm])'
    simple('lane_'+nm,f'Lane cover, {nm}',SAGE,f'''
  // Glued onto the case ledges. A track strip slides underneath it.
  sketch plan on xy {{ plate = {B2(29.4,85.2,4.8,202.4)} + {B2(31.2,83.4,190,YB)} - repeat(rect(8 mm, 6.8 mm), at: {pts([(sd*85.2,y) for y in POSTY])}) }}
  plate = extrude(plan, 1.4 mm)
  // The back wall is low near the middle, to clear the last arc lamp above it.
  sketch wall_plan on xy {{ wall = {B2(31.2,83.4,YB-2,YB)} }}
  wall = extrude(wall_plan, 8 mm)
  sketch high_plan on xy {{ high = {B2(49,83.4,YB-2,YB)} }}
  high = extrude(high_plan, {H-2.8-.1:.1f} mm)''')
simple('lens','Lamp lens',"#f7f7f2",'''
  // Print in clear or natural filament. The flange sits under the deck.
  param tall = 2.8 mm in 2..7 mm "Height above the flange"
  sketch flange_plan on xy { outline = circle(d: 7.2 mm) }
  flange = extrude(flange_plan, 0.9 mm)
  sketch lens_plan on flange.top { outline = circle(d: 4.9 mm) }
  lens = extrude(lens_plan, tall)
  crown = fillet(edges(lens.end), 0.7 mm)'''+BED,mat='PETG')
B=lambda d:f'  bought\n  designation "{d}"\n'
HOW=lambda p:f'  made by print(walls: 3, infill: 30, multicolor: true, piece: "{p}")\n  or made by print(process: "SLS"), material "PA12"\n'
WHITE='#f7f6f0'
BLACK,SKY,EARTH,AMBER='#2b2e31','#3f9fdc','#8a5a33','#f5b51e'
bzp=lambda r:f'repeat(circle(r: {r} mm), at: {pts(BZ)})'
MARKS="""    n2 = text("2", height: 4.2 mm, font: bold, at: [-39.03 mm, 12.30 mm], align: center)
    n3 = text("3", height: 4.2 mm, font: bold, at: [-41.60 mm, -2.64 mm], align: center)
    n4 = text("4", height: 4.2 mm, font: bold, at: [-38.64 mm, -17.52 mm], align: center)
    n5 = text("5", height: 4.2 mm, font: bold, at: [-30.55 mm, -30.34 mm], align: center)
    n6 = text("6", height: 4.2 mm, font: bold, at: [-18.40 mm, -39.41 mm], align: center)
    n7 = text("7", height: 4.2 mm, font: bold, at: [-3.81 mm, -43.53 mm], align: center)
    n8 = text("8", height: 4.2 mm, font: bold, at: [11.29 mm, -42.14 mm], align: center)
    n9 = text("9", height: 4.2 mm, font: bold, at: [24.89 mm, -35.43 mm], align: center)
    n10 = text("10", height: 4.2 mm, font: bold, at: [35.18 mm, -24.30 mm], align: center)
    n11 = text("11", height: 4.2 mm, font: bold, at: [40.80 mm, -10.22 mm], align: center)
    n12 = text("12", height: 4.2 mm, font: bold, at: [41.00 mm, 4.94 mm], align: center)
    t0 = turn(rect(1.3 mm, 2.7 mm, center: [0, 31.85 mm]), -40 deg)
    t1 = turn(rect(1.3 mm, 2.7 mm, center: [0, 31.85 mm]), -20 deg)
    t2 = turn(rect(1.3 mm, 2.7 mm, center: [0, 31.85 mm]), 20 deg)
    t3 = turn(rect(1.3 mm, 2.7 mm, center: [0, 31.85 mm]), 40 deg)
    x0 = move(turn(rect(1 mm, 3.4 mm), 45 deg) + turn(rect(1 mm, 3.4 mm), -45 deg), by: [-27.63 mm, 15.95 mm])
    x1 = move(turn(rect(1 mm, 3.4 mm), 45 deg) + turn(rect(1 mm, 3.4 mm), -45 deg), by: [27.63 mm, 15.95 mm])
    zero = polygon([[-1.9 mm, 33.2 mm], [1.9 mm, 33.2 mm], [0, 30.5 mm]])
    marks = n2 + n3 + n4 + n5 + n6 + n7 + n8 + n9 + n10 + n11 + n12 + t0 + t1 + t2 + t3 + x0 + x1 + zero
"""
simple('bezel','Horizon bezel',BLACK,f'''
  // The origin is on the deck, at the middle of the horizon. Lamps sit between the numbers, as the speed markers do.
  sketch plan on xy {{ outline = polygon([[0.000 mm, 0.000 mm], [37.235 mm, 23.813 mm], [37.977 mm, 24.155 mm], [38.783 mm, 24.285 mm], [39.594 mm, 24.192 mm], [40.351 mm, 23.884 mm], [40.996 mm, 23.383 mm], [41.482 mm, 22.727 mm], [43.610 mm, 18.315 mm], [45.270 mm, 13.707 mm], [46.445 mm, 8.952 mm], [47.122 mm, 4.101 mm], [47.293 mm, -0.794 mm], [46.958 mm, -5.681 mm], [46.118 mm, -10.507 mm], [44.785 mm, -15.220 mm], [42.970 mm, -19.769 mm], [40.696 mm, -24.107 mm], [37.984 mm, -28.186 mm], [34.866 mm, -31.963 mm], [31.373 mm, -35.398 mm], [27.545 mm, -38.452 mm], [23.420 mm, -41.095 mm], [19.045 mm, -43.296 mm], [14.465 mm, -45.034 mm], [9.731 mm, -46.288 mm], [4.892 mm, -47.046 mm], [0.000 mm, -47.300 mm], [-4.892 mm, -47.046 mm], [-9.731 mm, -46.288 mm], [-14.465 mm, -45.034 mm], [-19.045 mm, -43.296 mm], [-23.420 mm, -41.095 mm], [-27.545 mm, -38.452 mm], [-31.373 mm, -35.398 mm], [-34.866 mm, -31.963 mm], [-37.984 mm, -28.186 mm], [-40.696 mm, -24.107 mm], [-42.970 mm, -19.769 mm], [-44.785 mm, -15.220 mm], [-46.118 mm, -10.507 mm], [-46.958 mm, -5.681 mm], [-47.293 mm, -0.794 mm], [-47.122 mm, 4.101 mm], [-46.445 mm, 8.952 mm], [-45.270 mm, 13.707 mm], [-43.610 mm, 18.315 mm], [-41.482 mm, 22.727 mm], [-40.996 mm, 23.383 mm], [-40.351 mm, 23.884 mm], [-39.594 mm, 24.192 mm], [-38.783 mm, 24.285 mm], [-37.977 mm, 24.155 mm], [-37.235 mm, 23.813 mm]]) + circle(r: 33.4 mm) + {bzp(3.8)} + rect(5 mm, 5 mm, center: [0, -47 mm]) + turn(rect(5 mm, 6 mm, center: [0, 46 mm]), 116.565 deg) + turn(rect(5 mm, 6 mm, center: [0, 46 mm]), -116.565 deg) }}
  body = extrude(plan, 3.2 mm)
  rim = chamfer(edges(body.end), 0.5 mm)
  sketch glass_plan on xy(3.2 mm) {{ opening = circle(r: 29 mm) }}
  opening = cut(glass_plan)
  slope = chamfer(edges(opening.wall, body.end), 1.2 mm)
  sketch lamp_plan on xy {{ holes = repeat(circle(d: 5.2 mm), at: {pts([(x,y) for x,y,_ in ARC])}) + {bzp(1.7)} }}
  lamp_holes = cut(lamp_plan)
  sketch head_plan on xy(3.2 mm) {{ heads = {bzp(3.1)} }}
  heads = cut(head_plan, depth: 1.5 mm)
  sketch mark_plan on xy(3.2 mm) {{
{MARKS}  }}
  marks = cut(mark_plan, depth: 0.6 mm)
'''+BED,how=HOW('bezel'))
simple('bezel_marks','Bezel marks',WHITE,f'''
  sketch plan on xy(3.2 mm) {{
{MARKS}  }}
  marks = extrude(plan, 0.6 mm, down: true)''',how=HOW('bezel'))
simple('led_piece','Single LED piece','#f2f2ee','''
  sketch tape_plan on xy { outline = rect(10.4 mm, 16.667 mm) }
  tape = extrude(tape_plan, 1.4 mm)
  sketch led_plan on tape.top { chip = rect(5 mm, 5 mm) }
  chip = extrude(led_plan, 1.6 mm)''',mat='PETG',how=B('One LED cut from the WS2812B strip, Jaycar XC4390'))

def sector(r0,r1,a): # opening upward, a = degrees above the horizontal where it stops
    n=40; s=[math.radians(180-a+(180+2*a)*i/n) for i in range(n+1)]
    return 'polygon('+pts([(r1*math.cos(t),r1*math.sin(t)) for t in s]+[(r0*math.cos(t),r0*math.sin(t)) for t in s[::-1]])+')'
simple('arc_carrier','Arc lamp carrier',CREAM,f'''
  // Holds the 11 single LEDs just under the deck, facing up.
  sketch plan on xy {{ outline = {sector(27.5,46,24)} + {bzp(4)} }}
  plate = extrude(plan, 2 mm)
  sketch spacer_plan on xy {{ spacers = {bzp(3.2)} }}
  spacers = extrude(spacer_plan, 5.9 mm)
  sketch hole_plan on xy {{ holes = {bzp(1.35)} }}
  // The three bezel screws cut their own thread here. A nut would foul the token drawers.
  holes = cut(hole_plan)''')
def face(n,title,col,sign,marks):
    simple(n,title,col,'''
  sketch plan on xy { outline = (circle(r: 31 mm) & rect(70 mm, 35 mm, center: [0, @S@17.5 mm])) - circle(d: 3.4 mm) }
  face = extrude(plan, 1.2 mm)
'''.replace('@S@',sign),how=HOW(n))
    simple(n+'_marks',title+' lines',WHITE,'''
  // White lines stand proud, so one filament change at 1.2 mm prints them.
  sketch mark_plan on xy(1.2 mm) {
@M@
    marks = (all & circle(r: 28.4 mm)) - circle(r: 5.2 mm)
  }
  marks = extrude(mark_plan, 0.5 mm)'''.replace('@M@',marks),how=HOW(n))
def ladder(s):
    q='' if s>0 else '-'
    o=f'    line = rect(60 mm, 0.8 mm, center: [0, {q}0.4 mm])\n'
    o+=''.join(f'    p{k} = rect({w} mm, 0.9 mm, center: [0, {q}{y} mm])\n' for k,(y,w) in enumerate(((5.5,8),(11,17),(16.5,8),(22,17))))
    o+=''.join(f'    d{k} = text("{n}", height: 3 mm, font: bold, at: [{x} mm, {s*y-1.5} mm], align: center)\n' for k,(n,x,y) in enumerate((('10',-12.2,11),('10',12.2,11),('20',-12.2,22),('20',12.2,22))))
    return o
rays=''.join(f'    r{k} = turn(rect(0.7 mm, 13 mm, center: [0, 21.5 mm]), {a} deg)\n' for k,a in enumerate((103,117,-103,-117)))
S8=' + '.join(['line']+[f'p{k}' for k in range(4)]+[f'd{k}' for k in range(4)])
face('sky','Horizon sky',SKY,'',ladder(1)+'    all = '+S8)
face('ground','Horizon ground',EARTH,'-',ladder(-1)+rays+'    all = '+S8+' + r0 + r1 + r2 + r3')


simple('wing','Aircraft and pointer',AMBER,'''
  // Turn this toward the player with the higher die. The horizon behind it stays still.
  sketch hub_plan on xy { outline = circle(d: 9 mm) }
  hub = extrude(hub_plan, 1 mm)
  sketch plane_plan on xy(0.8 mm) {
    middle = circle(d: 9.6 mm)
    bars = polygon([[-23 mm, 1.2 mm], [-23 mm, -1.2 mm], [-11.5 mm, -1.2 mm], [-7 mm, -5.6 mm], [-2.5 mm, -3 mm], [2.5 mm, -3 mm], [7 mm, -5.6 mm], [11.5 mm, -1.2 mm], [23 mm, -1.2 mm], [23 mm, 1.2 mm], [10.6 mm, 1.2 mm], [6.6 mm, -2.7 mm], [3 mm, 0], [-3 mm, 0], [-6.6 mm, -2.7 mm], [-10.6 mm, 1.2 mm]])
    stem = rect(1.6 mm, 20 mm, center: [0, 13 mm])
    pointer = polygon([[-3.4 mm, 22 mm], [3.4 mm, 22 mm], [0, 28 mm]])
    outline = middle + bars + stem + pointer
  }
  plane = extrude(plane_plan, 2.4 mm)
  pivot = hole(plane.top, at: [0, 0], d: 3.3 mm, counterbore_d: 6.4 mm, counterbore_depth: 1.2 mm)
  frame print_bed = place(plane.top, at: [0, 0])''')
simple('hatch','Battery hatch',SAGE,'''
  // Origin on the table side. The cones keep the two countersunk screws flush.
  sketch plan on xy { outline = rect(55.8 mm, 54.4 mm, corner: 2 mm) }
  plate = extrude(plan, 2 mm)
  frame table_side = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])
  screws = hole(plate.start, at: [[-20 mm, 23.9 mm], [20 mm, -23.5 mm]], d: 3.4 mm, countersink_d: 6.4 mm)''')
simple('strip_bar','Strip bar',CREAM,'''
  param leds: count = 6 in 1..12 "LEDs"
  param pitch = 16.667 mm in 16..17.5 mm "LED strip pitch"
  param strip_t = 3.5 mm in 2.5..5 mm "LED strip thickness"
  param low = 54 mm "Screw below the middle"
  param high = 54 mm "Screw above the middle"
  sketch bar_plan on xy { outline = rect(11.2 mm, low + high + 8 mm, center: [0, (high - low) / 2], corner: 2 mm) }
  bar = extrude(bar_plan, 2 mm)
  // Spacers keep the strip from being crushed against the deck.
  sketch spacer_plan on xy { spacers = repeat(circle(d: 6.6 mm), at: [[0, -low], [0, high]]) }
  spacers = extrude(spacer_plan, strip_t + 2.4 mm)
  sketch hole_plan on xy { holes = repeat(circle(d: 3.4 mm), at: [[0, -low], [0, high]]) }
  holes = cut(hole_plan)''')
simple('keyswitch','Mini key switch','#c9ccd0','''
  // rough: 12 mm barrel, 29 mm deep. The origin is on the panel's outside; the barrel runs back.
  sketch barrel_plan on xy(2.5 mm) { outline = circle(d: 11.8 mm) }
  barrel = extrude(barrel_plan, 31.5 mm, down: true)
  sketch face_plan on xy { outline = circle(d: 15 mm) }
  face = extrude(face_plan, 2.4 mm)
  sketch nut_plan on xy(-2.5 mm) { outline = ngon(6, across: 14 mm) }
  nut = extrude(nut_plan, 2.4 mm, down: true)''',mat='1018 steel',how=B('Mini barrel key switch, 12 mm hole, Jaycar SM1027'))
simple('key','Switch key','#d9dce0','''
  // The origin is on the barrel's face.
  sketch bow_plan on xz { bow = slot(from: [0, 13 mm], to: [0, 15 mm], width: 13 mm) + rect(5 mm, 9 mm, center: [0, 4.5 mm]) - circle(d: 3.4 mm, center: [0, 17 mm]) }
  bow = extrude(bow_plan, 2 mm, both: true)''',mat='1018 steel',how=B(''))
simple('toggle','Toggle switch','#c9ccd0','''
  // rough: sized as a common miniature toggle; origin is the deck's underside.
  sketch body_plan on xy { outline = rect(8 mm, 13.2 mm) }
  body = extrude(body_plan, 9.5 mm, down: true)
  sketch lug_plan on xy(-9.5 mm) { lugs = repeat(rect(2 mm, 0.8 mm), at: [[0, -4.7 mm], [0, 0], [0, 4.7 mm]]) }
  lugs = extrude(lug_plan, 4.5 mm, down: true)
  sketch bush_plan on xy { outline = circle(d: 6 mm) }
  bush = extrude(bush_plan, 8 mm)
  sketch nut_plan on xy(3 mm) { outline = ngon(6, across: 8 mm) }
  nut = extrude(nut_plan, 2 mm)''',mat='1018 steel',how=B('SPDT miniature toggle, solder tag, Jaycar ST0335'))
simple('lever','Switch lever','#d9dce0','''
  // The origin is the pivot inside the bush.
  sketch rod_plan on xy(2.6 mm) { outline = circle(d: 2.8 mm) }
  rod = extrude(rod_plan, 9.4 mm)
  crown = fillet(edges(rod.end), 1 mm)
  frame pivot = place(origin: [0, 0, 0], z: [-1, 0, 0], x: [0, 1, 0])''',mat='1018 steel',how='  bought\n  designation ""\n')
simple('nano','Nano board','#1f6f8b','''
  // rough: board outline with its USB socket and pins as plain blocks.
  sketch board_plan on xy { outline = rect(18 mm, 46 mm) }
  board = extrude(board_plan, 1.6 mm)
  sketch usb_plan on board.top { usb = rect(8 mm, 8 mm, center: [0, -19 mm]) }
  usb = extrude(usb_plan, 3.6 mm)
  sketch chip_plan on board.top { chip = rect(7 mm, 7 mm, center: [0, 2 mm], turn: 45 deg) }
  chip = extrude(chip_plan, 1 mm)
  sketch pins_plan on xy { pins = repeat(rect(2.4 mm, 36 mm), at: [[-7.6 mm, 0], [7.6 mm, 0]]) }
  pins = extrude(pins_plan, 2.6 mm, down: true)''',mat='FR4" (density: 1850 kg/m3) //',how=B('Arduino-compatible Nano, Jaycar XC4414'))
t=open(P+'/nano.part.txt').read().replace('material "FR4" (density: 1850 kg/m3) //"','material "FR4" (density: 1850 kg/m3)'); open(P+'/nano.part.txt','w').write(t)

simple('battery','Battery holder with cells','#3a3d40','''
  // rough: 3 x AAA flat holder, 50 x 38 x 14 mm in one listing.
  sketch plan on xy { outline = rect(50 mm, 38 mm, corner: 2 mm) }
  tray = extrude(plan, 6 mm)
  sketch cells_plan on yz { cells = repeat(circle(d: 10.5 mm), at: [[-12 mm, 8 mm], [0, 8 mm], [12 mm, 8 mm]]) }
  cells = extrude(cells_plan, 44 mm, both: true)''',mat='Battery holder',how=B('3 x AAA flat holder with leads, Jaycar PH9272'))
q=P+'/battery.part.txt'; x=open(q).read().replace('"Battery holder"\n','"Battery holder" (density: 1700 kg/m3)\n').replace('cells_plan, 44 mm','cells_plan, 22 mm'); open(q,'w').write(x)
simple('strip','LED strip','#f2f2ee','''
  param leds: count = 7 in 1..12 "LEDs"
  param pitch = 16.667 mm "LED pitch"
  sketch tape_plan on xy { outline = rect(10.4 mm, leds * pitch) }
  tape = extrude(tape_plan, 1.4 mm)
  sketch led_plan on tape.top { chips = repeat(rect(5 mm, 5 mm), at: plot(i, from: 0, to: leds - 1, count: leds, at: [0, (i - (leds - 1) / 2) * pitch])) }
  chips = extrude(led_plan, 1.6 mm)''',mat='PETG',how=B('WS2812B strip, 60 LEDs per metre, cut from Jaycar XC4390'))
simple('screw','M3 screw','#c9ccd0','''
  param length = 12 mm in 6..20 mm "Length"
  sketch shank_plan on xy { outline = circle(d: 2.9 mm) }
  shank = extrude(shank_plan, length, down: true)
  sketch head_plan on xy { outline = circle(d: 5.6 mm) }
  head = extrude(head_plan, 2 mm)
  sketch cross_plan on head.top { cross = rect(3 mm, 0.7 mm) + rect(0.7 mm, 3 mm) }
  cross = cut(cross_plan, depth: 1 mm)''',mat='1018 steel',how=B('M3 x {length:mm} pan head'))

CARD='Greyboard'
def card(n,t,col,body):
    simple(n,t,col,body,mat=CARD,how=B('From your copy of the game'))
    q=P+f'/{n}.part.txt'; x=open(q).read().replace(f'"{CARD}"\n',f'"{CARD}" (density: 700 kg/m3)\n'); open(q,'w').write(x)
Z0=H+3            # the tray stands on the deck
WZ=27.2           # underside of the well, just above the aircraft pointer
WELL=28; TOP=WZ+1.4+WELL
simple('well','Storage well',SAGE,f'''
  // Holds the strips in two columns, with the module boards and booklets on top.
  param depth = {WELL} mm in 16..34 mm "Well depth"
  sketch plan on xy {{ outline = rect(106.8 mm, {YE} mm, center: [0, {YE/2} mm]) }}
  body = extrude(plan, depth + 1.4 mm)
  sketch room_plan on xy(depth + 1.4 mm) {{ room = rect(104.4 mm, {YE-2.4} mm, center: [0, {YE/2} mm]) }}
  room = cut(room_plan, depth: depth)
  // Thumb notches at both ends.
  sketch notch_plan on xy(depth + 1.4 mm) {{ notches = repeat(rect(30 mm, 8 mm, corner: 3 mm), at: [[0, 0], [0, {YE} mm]]) }}
  notches = cut(notch_plan, depth: 14 mm)''')
for sd,nm in((-1,'left'),(1,'right')):
    B2=lambda x0,x1,y0,y1: f'rect({x1-x0:.1f} mm, {y1-y0:.1f} mm, center: [{sd*(x0+x1)/2:.2f} mm, {(y0+y1)/2:.2f} mm], corner: 1.6 mm)'
    a,b=54.8,86.4; m=b-17.4
    # bays, front to back: tokens in full-width bays, dice in a single row at the back outer edge
    n9=5 if sd<0 else 4; yd=YE-1.4-n9*16.6-.4
    cells=[B2(m,b,yd,YE-1.4),B2(a,m-1.2,yd,YE-1.4)]
    cuts=[1.4,53,yd-1.2] if sd<0 else [1.4,49.6,102,yd-1.2]
    cells+=[B2(a,b,p+(0 if k==0 else 1.2),q) for k,(p,q) in enumerate(zip(cuts,cuts[1:]))]
    simple('bay_'+nm,f'Token bays, {nm}',SAGE,f'''
  // Glued to the side of the well. Its hollow underside stands over the switch levers.
  // rough: bay sizes are guesses. Measure your tokens.
  param height = {TOP-Z0:.1f} mm in 26..44 mm "Height"
  sketch plan on xy {{ outline = {B2(53.6,87.8,0,YE)} }}
  body = extrude(plan, height)
  sketch bay_plan on xy(height) {{ bays = {' + '.join(cells)} }}
  bays = cut(bay_plan, depth: height - 17.6 mm)
  sketch under_plan on xy(16.2 mm) {{ under = {B2(a,b,1.4,YE-1.4)} }}
  under = cut(under_plan, depth: 16.2 mm)
  // Arches clear the deck screws.
  sketch arch_plan on xy(2.6 mm) {{ arches = repeat(rect(8 mm, 7 mm), at: {pts([(sd*86,y) for y in POSTY])}) }}
  arches = cut(arch_plan, depth: 2.6 mm)
  // The inner wall stands on small feet between the raised dice tiles.
  sketch gap_plan on xy(2.6 mm) {{ gap = rect(3 mm, {YE-2.8} mm, center: [{sd*54.2} mm, {YE/2} mm]) - repeat(rect(4 mm, 2.4 mm), at: {pts([(sd*54.2,y) for y in(26.8,60.4,93.7,127,162,196.4,215)])}) }}
  gap = cut(gap_plan, depth: 2.6 mm)''')
RW=lambda p:BM('runway')
RMK=f'repeat(rect(5 mm, 20 mm), at: [[0, 24 mm], [0, 64 mm], [0, 104 mm], [0, 144 mm], [0, 184 mm]]) + repeat(rect(5 mm, 13 mm), at: row(from: [-72 mm, {YE-10} mm], to: [72 mm, {YE-10} mm], count: 13))'
simple('runway','Runway cover',SAGE,f'''
  // Covers the tray in storage. In play it lies behind the console and keeps the strips straight.
  sketch plan on xy {{ outline = rect(175.6 mm, {YE} mm, center: [0, {YE/2} mm], corner: 5 mm) }}
  plate = extrude(plan, 2.4 mm)
  sketch lane_plan on xy(2.4 mm) {{ lanes = repeat(rect(52.6 mm, {YE-20} mm, center: [0, {(YE-20)/2} mm]), at: [[{-CX} mm, -0.1 mm], [{CX} mm, -0.1 mm]]) }}
  lanes = cut(lane_plan, depth: 1.8 mm)
  sketch mark_plan on xy(2.4 mm) {{ marks = {RMK} }}
  marks = cut(mark_plan, depth: 0.6 mm)''',how=RW(0))
simple('runway_marks','Runway marks',CREAM,f'''
  sketch plan on xy {{ marks = {RMK} }}
  marks = extrude(plan, 0.6 mm)''',how=RW(0))
card('strip_stack','Your track strips','#27405f','''
  // rough: a stand-in for half of your spare strips. It isn't printed.
  sketch plan on xy { outline = rect(51 mm, 236 mm) }
  stack = extrude(plan, 21 mm)''')
card('game_flat','Module boards and booklets','#8d7b5c','''
  // rough: a stand-in for the module boards, rulebooks and Flight Log. It isn't printed.
  param thick = 6 mm in 2..12 mm "Stack height"
  sketch plan on xy { outline = rect(98 mm, 232 mm) }
  stack = extrude(plan, thick)''')
card('strip_blank','Your track strip','#27405f','''
  // rough: a plain stand-in for the strips from your own game. It isn't printed.
  param width = 51 mm in 40..52 mm "Width"
  param cell = 29 mm in 25..35 mm "Length of one space"
  param cells: count = 7 in 4..9 "Spaces"
  sketch plan on xy { outline = rect(width, cell * cells, center: [0, cell * cells / 2]) }
  card = extrude(plan, 1.8 mm)
  sketch line_plan on card.top { lines = repeat(rect(width, 0.6 mm), at: plot(i, from: 1, to: cells - 1, count: cells - 1, at: [0, i * cell])) }
  lines = cut(line_plan, depth: 0.3 mm)
  frame way = place(origin: [0, 0, 0], z: [0, -1, 0], x: [1, 0, 0])''')
card('box_lid','Original box lid','#9fb6c4','''
  // rough: a plain stand-in for your own lid, 255 x 185 x 50 mm in listings. It isn't printed.
  sketch plan on xy { outline = rect(185 mm, 255 mm) }
  block = extrude(plan, 50 mm)
  hollow = shell(open: block.top, wall: 1.8 mm)''')
# assembly
A=['partdown 3','assembly "Tandem two-seat dice console" {','  param packed: count = 0 in 0..1 "0 = set up to play, 1 = packed in the box"']; J=[]; n=0
def fr(x,y,z,zz='[0, 0, 1]',xx='[1, 0, 0]',lift=True):
    global n; n+=1
    J.append(f'  frame f{n} = place(origin: [{x:.3f} mm, {y:.3f} mm, {z:.3f} mm], z: {zz}, x: {xx})'); return f'f{n}'
def put(use,file,places,args='',inner=None,zz='[0, 0, 1]',xx='[1, 0, 0]',lift=True):
    c=len(places)
    A.append(f'  use {use} = {"assembly" if inner else "part"}("{file}.{"asm" if inner else "part"}"{args}{f", copies: {c}" if c>1 else ""})')
    for i,(x,y,z) in enumerate(places):
        f=fr(x,y,z,zz,xx,lift); J.append(f'  joint j{n} = fixed({f}, {use}{f"[{i}]" if c>1 else ""}{"."+inner if inner else ""}.base, same_way: true)')
def sub(f,t,a,b,z):
    w(f+'.asm',f'partdown 3\nassembly "{t}" {{\n  use {a}\n  use {b}\n  frame top = place(origin: [0, 0, {z} mm], z: [0, 0, 1], x: [1, 0, 0])\n  joint on_top = fixed(top, {b.split()[0]}.base, same_way: true)\n}}')

D=H+3
put('case','case',[(0,0,0)])
for nm in('right','left'): put('lane_'+nm,'lane_'+nm,[(0,0,2.8)])
sub('panel','Panel','deck = part("deck.part")','trim = part("trim.part")',3); put('panel','panel',[(0,0,H)],inner='deck')
for nm,ps in T: put(nm+'_tile',nm,[(x,y,D-1.2) for x,y in ps])
put('lenses','lens',[(x,y,H+0.05) for x,y in lamps])
put('arc_lenses','lens',[(x,y,H+0.05) for x,y in abszc],', tall: 6 mm')
for q,tt in(('bezel','Horizon bezel'),('sky','Horizon sky'),('ground','Horizon ground')): sub(q+'_set',tt,f'body = part("{q}.part")',f'marks = part("{q}_marks.part")',0 if q=='bezel' else 0)
put('bezel','bezel_set',[(0,YC,D)],inner='body')
for q in('sky','ground'): put(q,q+'_set',[(0,YC,D-1.2)],inner='body')
put('arc_carrier','arc_carrier',[(0,YC,H-5.9)])
put('bezel_screws','screw',[(x,y,D+1.7) for x,y in bzs],', length: 10 mm')
A.append('  use wing = part("wing.part")'); f=fr(0,YC,D); J.append(f'  joint tilt = revolute({f}, wing.base, limit: -60..60 deg, at: 0 deg, same_way: true)')
put('pivot_screw','screw',[(0,YC,D+2)],', length: 10 mm')
A.append('  use arc_leds = part("led_piece.part", copies: 11)')
for i,(x,y,a) in enumerate(ARC):
    s=180 if i%2 else 0; c,q=math.cos(math.radians(a+s)),math.sin(math.radians(a+s))
    f=fr(x,YC+y,H-3.9,xx=f'[{c:.5f}, {-q:.5f}, 0]'); J.append(f'  joint arc_led_{i} = fixed({f}, arc_leds[{i}].base, same_way: true)')
put('hatch','hatch',[(0,211.5,0)]); put('battery','battery',[(0,211.7,2.1)])
bz=H-5.9
for nm,x,mid,leds,(lo,hi) in(('left',-LX,LB,6,(45.4,153.3)),('right',LX,RB,7,(28.7,153.3)),('spine',0,SB,5,(28.7,122.5))):
    put(nm+'_bar','strip_bar',[(x,mid,bz)],f', leds: {leds}, low: {mid-lo:.3f} mm, high: {hi-mid:.3f} mm'); put(nm+'_strip','strip',[(x,mid,bz+2)],f', leds: {leds}')
put('toggles','toggle',[(x,y,H) for x,y in sw])
names=['gear_5','gear_3','gear_1','flap_4','flap_3','flap_2','flap_1','brake_6','brake_4','brake_2']
A.append('  use levers = part("lever.part", copies: 10)')
for i,(x,y) in enumerate(sw):
    f=fr(x,y,H+6,'[-1, 0, 0]','[0, 1, 0]'); J.append(f'  joint {names[i]} = revolute({f}, levers[{i}].pivot, limit: -18..18 deg, at: -18 deg, same_way: true)')
put('key_switches','keyswitch',[(x,0,9.2) for x in(-23,23)],zz='[0, -1, 0]')
A.append('  use keys = part("key.part", copies: 2)')
for i,x in enumerate((-23,23)):
    n+=1; J.append(f'  frame f{n} = place(origin: [{x} mm + packed * {[-62,-74][i]-x} mm, -2.6 mm + packed * 18 mm, 9.2 mm + packed * 37 mm], z: [0, -1 + 2 * packed, 0], x: [1 - packed, 0, packed])')
    J.append(f'  joint {("power_left","power_right")[i]} = revolute(f{n}, keys[{i}].base, limit: -90..0 deg, at: 0 deg, same_way: true)')
put('nano','nano',[(3,25.6,4.6)])
put('deck_screws','screw',[(x,y,D) for x,y in case],', length: 10 mm')
put('bar_screws','screw',[(x,y,D) for x,y in bar+spine])
def tray(use,file,x,y,z,inner=None,args=''):
    # Places in the closed box; in play the tray stands in the upturned lid beside the console.
    global n; n+=1
    A.append(f'  use {use} = {"assembly" if inner else "part"}("{file}.{"asm" if inner else "part"}"{args})')
    J.append(f'  frame f{n} = place(origin: [{x} mm + (1 - packed) * 196 mm, {y} mm, {z:.2f} mm - (1 - packed) * {Z0-1.8:.2f} mm], z: [0, 0, 1], x: [1, 0, 0])'); J.append(f'  joint {use}_at = fixed(f{n}, {use}{"."+inner if inner else ""}.base, same_way: true)')
tray('well','well',0,0,WZ); tray('bay_left','bay_left',0,0,Z0); tray('bay_right','bay_right',0,0,Z0)
tray('strips_a','strip_stack',-26,YE/2,WZ+1.45); tray('strips_b','strip_stack',26,YE/2,WZ+1.45); tray('flat_parts','game_flat',0,YE/2,WZ+1.45+21)
sub('runway_set','Runway cover','plate = part("runway.part")','marks = part("runway_marks.part")',2.4-.6)
A.append('  use runway = assembly("runway_set.asm")'); n+=1
J.append(f'  frame f{n} = place(origin: [0, (1 - packed) * {YE+.6} mm, packed * {TOP:.2f} mm], z: [0, 0, 1], x: [1, 0, 0])'); J.append(f'  joint runway_at = fixed(f{n}, runway.plate.base, same_way: true)')
A.append('  use box_lid = part("box_lid.part")'); n+=1
J.append(f'  frame f{n} = place(origin: [(1 - packed) * 196 mm, 120.3 mm, packed * {TOP+2.4+1.85:.2f} mm], z: [0, 0, 1 - 2 * packed], x: [1, 0, 0])'); J.append(f'  joint box_lid_at = fixed(f{n}, box_lid.base, same_way: true)')
for i,nm in enumerate(('approach','altitude')):
    x=(-CX,CX)[i]
    A.append(f'  use {nm}_strip = part("strip_blank.part")')
    J.append(f'  frame {nm}_way = place(origin: [{x} mm, 209 mm, 0.65 mm], z: [0, -1, 0], x: [1, 0, 0])')
    J.append(f'  joint {nm} = prismatic({nm}_way, {nm}_strip.way, limit: 0..203 mm, at: packed * 202 mm, same_way: true)')
w('main.asm','\n'.join(A+J+['  fit deck_threads = threaded(deck_screws, case)','  fit bezel_threads = threaded(bezel_screws, arc_carrier)','  pose left_bank = [tilt: 40 deg]','}']))
