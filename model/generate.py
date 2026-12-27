import os,sys
P=sys.argv[1]
SAGE,CREAM,BLUE,GOLD='#7f9c8a','#efe6d0','#2f5fa8','#e58a1f'
def w(n,t): open(os.path.join(P,n+'.txt'),'w').write(t.strip()+'\n')
Y=lambda k: 21+k*50/3
PRINT='  made by print(walls: 3, infill: 20{x})\n  or made by print(process: "SLS"), material "PA12"\n'
def yk(k): return f'(row0 + {k} * pitch)'
def pts(l): return '['+', '.join(f'[{x} mm, {y}]' for x,y in l)+']'
H=39; OX,IX,LX,TX=58,30,79.5,91.5; CX=44.5
gear=[(-OX,yk(k)) for k in(4,6,8)]; flap=[(OX,yk(k)) for k in(2,4,6,8)]
brake=[(-IX,yk(k)) for k in(3,5,7)]; focus=[(IX,yk(k)) for k in(3,5,7)]
other=[(-OX,yk(2)),(OX,yk(0)),(IX,yk(0)),(-IX,yk(9)),(IX,yk(9)),(-66,'222 mm'),(66,'222 mm')]
pads=gear+flap+brake+focus+other
tog=[(-TX,y) for _,y in gear]+[(TX,y) for _,y in flap]+[(-12.5,y) for _,y in brake]
keys=[(-85.5,'222 mm'),(85.5,'222 mm')]
YC=225.1
lamps=[(-LX,yk(k)) for k in(3,4,5,6,7,8)]+[(LX,yk(k)) for k in(2,4,6,8)]+[(0,yk(k)) for k in(7,5,3)]
case=[(sx*94.5,f'{y} mm') for sx in(-1,1) for y in(6,132.5,143,284)]+[(0,'284 mm')]
bar=[(sx*LX,yk(k)) for sx in(-1,1) for k in(1,9)]+[(11.2,yk(k)) for k in(-0.5,5,7,9)]
half_seam=[(120,137.7),(86.5,137.7),(86.5,146),(71.5,146),(71.5,140.6),(44,140.6),(44,154.3),(7.7,154.3),(7.7,141.9)]
seam='['+', '.join(f'[{x} mm, {y} mm]' for x,y in [(-a,b) for a,b in half_seam]+half_seam[::-1])+', '
common='''  param half: count = 0 in 0..1 "0 = front half, 1 = back half"
  param pitch = 16.667 mm in 16..17.5 mm "LED strip pitch"
  param row0 = 21 mm in 20..22 mm "First LED from front edge"
  param die = 16 mm in 14..17 mm "Dice size"
  let pocket_w = die + 3 mm
'''
def halfshape():
    return f'    front_side = polygon({seam}[120 mm, -20 mm], [-120 mm, -20 mm]])\n    back_side = polygon({seam}[120 mm, 310 mm], [-120 mm, 310 mm]])\n'
# suppressing the half by an offset avoids needing conditional shapes
def pick(expr):
    return f'(({expr}) & move(front_side, by: [half * 1000 mm, 0])) + (({expr}) & move(back_side, by: [(1 - half) * 1000 mm, 0]))'
w('deck.part',f'''
partdown 3
part "Deck" {{
  material "PLA"
  color "{SAGE}"
  made by print(walls: 3, infill: 25, multicolor: true, piece: "@")
  or made by print(process: "SLS"), material "PA12"
{common}  param thick = 3 mm in 2.4..4 mm "Deck thickness"
  param toggle_d = 6.5 mm in 5..7 mm "Toggle bush hole"
  param power_d = 12.2 mm in 6..20 mm "Power switch hole"
  param lane = 52 mm in 45..54 mm "Track strip width"
  // The seam zigzags between the pads, so no pad or lamp is cut in two.
  sketch plan on xy {{
{halfshape()}    panel = rect(199 mm, 290 mm, center: [0, 145 mm], corner: 8 mm)
    // rough: toggle bush is taken as 1/4 inch; check it against the switch bought.
    toggles = repeat(circle(d: toggle_d), at: {pts(tog)})
    lamps = repeat(circle(d: 5.2 mm), at: {pts(lamps)})
    screws = repeat(circle(d: 3.4 mm), at: {pts(case+bar)})
    pivot = circle(d: 3.4 mm, center: [0, 225.1 mm]) + repeat(circle(d: 7 mm), at: [[-12 mm, 232 mm], [12 mm, 232 mm]]) + repeat(circle(d: 2.7 mm), at: [[-14.000 mm, 178.100 mm], [14.000 mm, 178.100 mm], [-14.000 mm, 259.100 mm], [14.000 mm, 259.100 mm]])
    // Open windows show the current space of each track strip, planes and all.
    windows = repeat(rect(lane - 4 mm, 60 mm, corner: 2 mm), at: [[-44.5 mm, 282 mm], [44.5 mm, 282 mm]])
    power = repeat(circle(d: power_d), at: {pts(keys)})
    body = panel - toggles - lamps - screws - pivot - windows - power
    outline = {pick("body")}
  }}
  deck = extrude(plan, thick)
  // Shallow seats locate the coloured tiles.
  sketch seat_plan on xy(thick) {{ seats = repeat(rect(pocket_w, pocket_w, corner: 1.5 mm), at: {pts(pads)}) }}
  seats = cut(seat_plan, depth: 1.2 mm)
  // Lens flanges sit in these from below.
  sketch flange_plan on xy {{ flanges = repeat(circle(d: 7.6 mm), at: {pts(lamps)}) }}
  flange_seats = cut(flange_plan, depth: -1 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame print_bed = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])
}}
'''.replace('cut(flange_plan, depth: -1 mm)','cut(flange_plan, depth: 1 mm)').replace('sketch flange_plan on xy {','sketch flange_plan on xy(1 mm) {'))
nums='\n'.join(f'    n{n} = text("{n}", height: 5 mm, font: bold, at: [0, row0 + {9.5-n} * pitch - 2.5 mm], align: center)' for n in range(2,7))+'\n    bk = text("BRAKES", height: 3 mm, font: bold, at: [0, 53 mm], align: center)'
numsum=' + '.join(f'n{n}' for n in range(2,7))+' + bk'
import math
ticks='@@'
def label(n,s,x,y,h): return f'    {n} = text("{s}", height: {h} mm, font: bold, at: [{x} mm, {y} mm], align: center)\n'
arrows='repeat(polygon([[-3 mm, 2 mm], [3 mm, 2 mm], [0, -2.4 mm]]), at: '+pts([(OX,yk(k)) for k in(3,5,7)]+[(-IX,yk(k)) for k in(4,6)])+')'
traces='repeat(rect(33 mm, 1.2 mm), at: '+pts([(-58.6,yk(k)) for k in(3,5,7)])+')'
words=label('w1','POSITION',-62,237.5,3.2)+label('w2','ALTITUDE',62,237.5,3.2)+label('w3','REROLL',-85.5,249.5,3)+label('w4','REROLL',85.5,249.5,3)+label('w5','POWER',-85.5,205,3)+label('w6','POWER',85.5,205,3)+''.join(label(f'c{i}','+/-1',x,5.4,3.2) for i,x in enumerate((-60,-39.5,-19)))
nests='repeat(circle(d: coffee_d + 2.4 mm) - circle(d: coffee_d), at: [[-60 mm, 21 mm], [-39.5 mm, 21 mm], [-19 mm, 21 mm]]) + repeat(circle(d: reroll_d + 2.4 mm) - circle(d: reroll_d), at: [[-85.5 mm, 268 mm], [85.5 mm, 268 mm]])'
now='repeat(polygon([[-4 mm, 0], [4 mm, 0], [0, 5 mm]]), at: [[-62 mm, 244 mm], [62 mm, 244 mm]])'
w('trim.part',f'''
partdown 3
part "Trim" {{
  material "PLA"
  color "{CREAM}"
  made by print(walls: 3, infill: 25, multicolor: true, piece: "@")
  or made by print(process: "SLS"), material "PA12"
{common}  // rough: token sizes are guesses. Measure yours.
  param coffee_d = 16.5 mm in 12..17.5 mm "Coffee token spot"
  param reroll_d = 21 mm in 12..22 mm "Reroll token spot"
  // Everything here stands above the deck, so one filament change makes it.
  sketch rims_plan on xy {{
{halfshape()}    outer = repeat(rect(pocket_w + 3.4 mm, pocket_w + 3.4 mm, corner: 3 mm), at: {pts(pads)})
    inner = repeat(rect(pocket_w, pocket_w, corner: 1.5 mm), at: {pts(pads)})
    all = outer - inner
    outline = {pick("all")}
  }}
  rims = extrude(rims_plan, 2.4 mm)
  sketch marks_plan on xy {{
{halfshape()}{nums}
    spine = rect(15.2 mm, 97 mm, center: [0, 107 mm], corner: 3.6 mm) - rect(13 mm, 94.8 mm, center: [0, 107 mm], corner: 2.5 mm)
{words}    name = text("TANDEM", height: 5.6 mm, font: bold, at: [0, 270.6 mm], align: center)
    under = rect(32 mm, 1.2 mm, center: [0, 266.8 mm])
    arrows = {arrows}
    traces = {traces}
    nests = {nests}
    now = {now}
    all = {numsum} + spine + name + under + arrows + traces + nests + now + w1 + w2 + w3 + w4 + w5 + w6 + c0 + c1 + c2
    outline = {pick("all")}
  }}
  marks = extrude(marks_plan, 1 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}
''')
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
tl('p_axis','Pilot tilt tile',BLUE,'TILT','MUST',[(-66,222)]); tl('p_thrust','Pilot thrust tile',BLUE,'THRUST','MUST',[(-IX,Y(9))]); tl('p_radio','Pilot radio tile',BLUE,'RADIO','',[(-OX,Y(2))])
for k,b in((8,'1/2'),(6,'3/4'),(4,'5/6')): tl('p_gear'+b.replace('/',''),f'Gear tile {b}',BLUE,b,'GEAR',[(-OX,Y(k))])
for k,b in((7,'2'),(5,'4'),(3,'6')): tl('p_brake'+b,f'Brake tile {b}',BLUE,b,'BRAKE',[(-IX,Y(k))])
tl('c_axis','Copilot tilt tile',GOLD,'TILT','MUST',[(66,222)]); tl('c_thrust','Copilot thrust tile',GOLD,'THRUST','MUST',[(IX,Y(9))]); tl('c_radio','Copilot radio tile',GOLD,'RADIO','',[(OX,Y(0)),(IX,Y(0))])
for k,b in((8,'1/2'),(6,'2/3'),(4,'4/5'),(2,'5/6')): tl('c_flap'+b.replace('/',''),f'Flap tile {b}',GOLD,b,'FLAPS',[(OX,Y(k))])
tl('focus','Focus tile',CREAM,'FOCUS','',[(IX,Y(k)) for k in(3,5,7)])
RESTS='['+', '.join(f'[{sx*x} mm, {y} mm]' for sx in(-1,1) for x in(22,67) for y in(62,104,180,268))+']'
PEGS='['+', '.join(f'[{sx*x} mm, {y} mm]' for sx in(-1,1) for x,y in((67,62),(44.5,132.5),(67,180),(67,268)))+']'
w('case.part',f'''
partdown 3
part "Case" {{
  material "PLA"
  color "{SAGE}"
  made by print(walls: 3, infill: 15)
  or made by print(process: "SLS"), material "PA12"
  param half: count = 0 in 0..1 "0 = front half, 1 = back half"
  param height = 39 mm in 33..45 mm "Case height under the deck"
  param wall = 3 mm in 2.4..4 mm "Wall and floor thickness"
  sketch plan on xy {{ outline = rect(199 mm, 290 mm, center: [0, 145 mm], corner: 8 mm) }}
  block = extrude(plan, height)
  hollow = shell(open: block.top, wall: wall)
  // Posts take the deck screws, which cut their own thread in the 2.7 mm holes.
  sketch post_plan on xy(1 mm) {{ posts = (repeat(circle(d: 8 mm), at: {pts(case)}) + repeat(rect(8 mm, 8 mm), at: {pts([(x+(4 if x>0 else -4)*0.5,y) for x,y in case])})) & rect(198 mm, 289 mm, center: [0, 145 mm], corner: 7.5 mm) }}
  posts = extrude(post_plan, height - 1 mm)
  // Pillars hold up the deck beside its seam, and the wall joins the two halves.
  sketch joint_plan on xy(1 mm) {{ joint = rect(195 mm, 6.4 mm, center: [0, 137.7 mm]) }}
  joint_wall = extrude(joint_plan, 13 mm)
  sketch pillar_plan on xy(1 mm) {{ pillars = repeat(rect(8 mm, 18 mm), at: [[-44.5 mm, 137.7 mm], [44.5 mm, 137.7 mm]]) }}
  pillars = extrude(pillar_plan, height - 5.8 mm)
  // Posts carry the track guides, which carry the deck over the hidden track strips.
  sketch rest_plan on xy(1 mm) {{ rests = repeat(rect(8 mm, 8 mm), at: {RESTS}) }}
  rests = extrude(rest_plan, height - 5.8 mm)
  sketch peg_plan on xy(height - 5 mm) {{ pegs = repeat(circle(d: 5 mm), at: {PEGS}) }}
  pegs = extrude(peg_plan, 1.4 mm)
  // End blocks hold the Nano up so that its pins hang free.
  sketch nano_plan on xy(1 mm) {{ blocks = rect(22 mm, 3.4 mm, center: [-67 mm, 4.4 mm]) + rect(22 mm, 5 mm, center: [-67 mm, 49.4 mm]) }}
  nano_blocks = extrude(nano_plan, 13.4 mm)
  sketch nano_stop_plan on xy(1 mm) {{ stops = rect(22 mm, 2 mm, center: [-67 mm, 51 mm]) + repeat(rect(1.6 mm, 5 mm), at: [[-77.2 mm, 49.4 mm], [-56.8 mm, 49.4 mm]]) }}
  nano_stops = extrude(nano_stop_plan, 16.4 mm)
  sketch boss_plan on xy(1 mm) {{ bosses = repeat(circle(d: 8 mm), at: [[-37 mm, 222 mm], [37 mm, 222 mm]]) }}
  bosses = extrude(boss_plan, 9 mm)
  sketch battery_plan on xy {{ door = rect(64 mm, 54 mm, center: [0, 222 mm], corner: 2 mm) }}
  battery_door = cut(battery_plan)
  sketch post_hole_plan on xy(height) {{ holes = repeat(circle(d: 2.7 mm), at: {pts(case)}) }}
  post_holes = cut(post_hole_plan, depth: 12 mm)
  sketch boss_hole_plan on xy {{ holes = repeat(circle(d: 2.7 mm), at: [[-37 mm, 222 mm], [37 mm, 222 mm]]) }}
  boss_holes = cut(boss_hole_plan)
  sketch usb_plan on xz {{ port = rect(12 mm, 8 mm, center: [-67 mm, 18 mm], corner: 1.5 mm) }}
  usb_port = cut(usb_plan, depth: 3.5 mm)
  sketch bolt_plan on xz(-137.7 mm) {{ bolts = repeat(circle(d: 3.4 mm), at: [[-62 mm, 8 mm], [-14 mm, 8 mm], [14 mm, 8 mm], [62 mm, 8 mm]]) }}
  joint_bolts = cut(bolt_plan, depth: 10 mm, both: true)
  // The track strips slide in over these gaps in the back wall.
  sketch gate_plan on xy(height) {{ gates = repeat(rect(57 mm, 8 mm), at: [[-44.5 mm, 288.5 mm], [44.5 mm, 288.5 mm]]) }}
  gates = cut(gate_plan, depth: 4.8 mm)
  // Pads for the side latches that hold the closed box together.
  sketch near_boss_plan on xz(-72 mm) {{ pads = polygon([[-99 mm, 12 mm], [-102.7 mm, 16 mm], [-102.7 mm, 26 mm], [-99 mm, 26 mm]]) + polygon([[99 mm, 12 mm], [102.7 mm, 16 mm], [102.7 mm, 26 mm], [99 mm, 26 mm]]) }}
  near_bosses = extrude(near_boss_plan, 10 mm, both: true)
  sketch near_pivot_plan on yz {{ hole = circle(d: 3.4 mm, center: [72 mm, 21 mm]) }}
  near_pivots = cut(near_pivot_plan, depth: 230 mm, both: true)
  sketch far_boss_plan on xz(-200 mm) {{ pads = polygon([[-99 mm, 12 mm], [-102.7 mm, 16 mm], [-102.7 mm, 26 mm], [-99 mm, 26 mm]]) + polygon([[99 mm, 12 mm], [102.7 mm, 16 mm], [102.7 mm, 26 mm], [99 mm, 26 mm]]) }}
  far_bosses = extrude(far_boss_plan, 10 mm, both: true)
  sketch far_pivot_plan on yz {{ hole = circle(d: 3.4 mm, center: [200 mm, 21 mm]) }}
  far_pivots = cut(far_pivot_plan, depth: 230 mm, both: true)
  foot_edge = chamfer(edges(block.bottom, block.sides), 1 mm)
  seam = split(by: xz(-137.7 mm), half: 1 - half)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame print_bed = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])
}}''')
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
NOTRAY=lambda *a,**k:0
NOTRAY('tray','Token tray',CREAM,'''
  sketch cup_plan on xy { outline = rect(44 mm, 32 mm, corner: 3.7 mm) }
  cup = extrude(cup_plan, 14 mm, down: true)
  sketch flange_plan on xy { outline = rect(48 mm, 36 mm, corner: 5 mm) }
  flange = extrude(flange_plan, 1.4 mm)
  sketch well_plan on flange.top { outline = rect(41 mm, 29 mm, corner: 6 mm) }
  // A round floor lets a finger sweep tokens out.
  well = cut(well_plan, depth: 14 mm)
  scoop = fillet(edges(well.floor), 5 mm)
  frame print_bed = place(origin: [0, 0, -14 mm], z: [0, 0, -1], x: [1, 0, 0])''')
B=lambda d:f'  bought\n  designation "{d}"\n'
HOW=lambda p:f'  made by print(walls: 3, infill: 30, multicolor: true, piece: "{p}")\n  or made by print(process: "SLS"), material "PA12"\n'
WHITE='#f7f6f0'
BLACK,SKY,EARTH,AMBER='#2b2e31','#3f9fdc','#8a5a33','#f5b51e'
simple('bezel','Horizon bezel',BLACK,'''
  // The origin is on the deck, at the middle of the horizon. Lamps sit between the numbers, as the speed markers do.
  sketch plan on xy {
    outline = polygon([[0.000 mm, 0.000 mm], [37.235 mm, 23.813 mm], [37.977 mm, 24.155 mm], [38.783 mm, 24.285 mm], [39.594 mm, 24.192 mm], [40.351 mm, 23.884 mm], [40.996 mm, 23.383 mm], [41.482 mm, 22.727 mm], [43.610 mm, 18.315 mm], [45.270 mm, 13.707 mm], [46.445 mm, 8.952 mm], [47.122 mm, 4.101 mm], [47.293 mm, -0.794 mm], [46.958 mm, -5.681 mm], [46.118 mm, -10.507 mm], [44.785 mm, -15.220 mm], [42.970 mm, -19.769 mm], [40.696 mm, -24.107 mm], [37.984 mm, -28.186 mm], [34.866 mm, -31.963 mm], [31.373 mm, -35.398 mm], [27.545 mm, -38.452 mm], [23.420 mm, -41.095 mm], [19.045 mm, -43.296 mm], [14.465 mm, -45.034 mm], [9.731 mm, -46.288 mm], [4.892 mm, -47.046 mm], [0.000 mm, -47.300 mm], [-4.892 mm, -47.046 mm], [-9.731 mm, -46.288 mm], [-14.465 mm, -45.034 mm], [-19.045 mm, -43.296 mm], [-23.420 mm, -41.095 mm], [-27.545 mm, -38.452 mm], [-31.373 mm, -35.398 mm], [-34.866 mm, -31.963 mm], [-37.984 mm, -28.186 mm], [-40.696 mm, -24.107 mm], [-42.970 mm, -19.769 mm], [-44.785 mm, -15.220 mm], [-46.118 mm, -10.507 mm], [-46.958 mm, -5.681 mm], [-47.293 mm, -0.794 mm], [-47.122 mm, 4.101 mm], [-46.445 mm, 8.952 mm], [-45.270 mm, 13.707 mm], [-43.610 mm, 18.315 mm], [-41.482 mm, 22.727 mm], [-40.996 mm, 23.383 mm], [-40.351 mm, 23.884 mm], [-39.594 mm, 24.192 mm], [-38.783 mm, 24.285 mm], [-37.977 mm, 24.155 mm], [-37.235 mm, 23.813 mm]]) + circle(r: 34 mm) + slot(from: [-10.08 mm, -33.84 mm], to: [-14 mm, -47 mm], width: 8.8 mm) + slot(from: [10.08 mm, -33.84 mm], to: [14 mm, -47 mm], width: 8.8 mm) + slot(from: [-10.08 mm, 24.48 mm], to: [-14 mm, 34 mm], width: 8.8 mm) + slot(from: [10.08 mm, 24.48 mm], to: [14 mm, 34 mm], width: 8.8 mm) + repeat(circle(r: 4.4 mm), at: [[-14.000 mm, -47.000 mm], [14.000 mm, -47.000 mm], [-14.000 mm, 34.000 mm], [14.000 mm, 34.000 mm]])
  }
  body = extrude(plan, 10.6 mm)
  rim = chamfer(edges(body.end), 0.6 mm)
  sketch cavity_plan on xy(7.6 mm) {
    room = polygon([[0.000 mm, 0.000 mm], [37.945 mm, 22.799 mm], [38.362 mm, 22.979 mm], [38.812 mm, 23.042 mm], [39.263 mm, 22.984 mm], [39.682 mm, 22.807 mm], [40.040 mm, 22.527 mm], [40.310 mm, 22.161 mm], [42.387 mm, 17.871 mm], [44.009 mm, 13.388 mm], [45.158 mm, 8.762 mm], [45.822 mm, 4.042 mm], [45.994 mm, -0.722 mm], [45.673 mm, -5.478 mm], [44.861 mm, -10.175 mm], [43.567 mm, -14.763 mm], [41.805 mm, -19.192 mm], [39.594 mm, -23.416 mm], [36.958 mm, -27.387 mm], [33.926 mm, -31.065 mm], [30.529 mm, -34.409 mm], [26.804 mm, -37.384 mm], [22.791 mm, -39.957 mm], [18.534 mm, -42.101 mm], [14.077 mm, -43.793 mm], [9.470 mm, -45.015 mm], [4.760 mm, -45.753 mm], [0.000 mm, -46.000 mm], [-4.760 mm, -45.753 mm], [-9.470 mm, -45.015 mm], [-14.077 mm, -43.793 mm], [-18.534 mm, -42.101 mm], [-22.791 mm, -39.957 mm], [-26.804 mm, -37.384 mm], [-30.529 mm, -34.409 mm], [-33.926 mm, -31.065 mm], [-36.958 mm, -27.387 mm], [-39.594 mm, -23.416 mm], [-41.805 mm, -19.192 mm], [-43.567 mm, -14.763 mm], [-44.861 mm, -10.175 mm], [-45.673 mm, -5.478 mm], [-45.994 mm, -0.722 mm], [-45.822 mm, 4.042 mm], [-45.158 mm, 8.762 mm], [-44.009 mm, 13.388 mm], [-42.387 mm, 17.871 mm], [-40.310 mm, 22.161 mm], [-40.040 mm, 22.527 mm], [-39.682 mm, 22.807 mm], [-39.263 mm, 22.984 mm], [-38.812 mm, 23.042 mm], [-38.362 mm, 22.979 mm], [-37.945 mm, 22.799 mm]]) + circle(r: 32.1 mm)
    posts = repeat(circle(r: 3.3 mm), at: [[-14.000 mm, -47.000 mm], [14.000 mm, -47.000 mm], [-14.000 mm, 34.000 mm], [14.000 mm, 34.000 mm]])
    // Ribs stop each lamp's light reaching its neighbours.
    ribs = turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -290.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -269.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -248.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -227.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -206.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -185.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -164.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -143.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -122.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -101.25 deg) + turn(rect(1.2 mm, 7.5 mm, center: [0, 38.25 mm]), -80.25 deg)
    cavity = room - posts - ribs
  }
  cavity = cut(cavity_plan, depth: 7.6 mm)
  sketch glass_plan on xy(10.6 mm) { opening = circle(r: 29 mm) }
  opening = cut(glass_plan)
  slope = chamfer(edges(opening.wall, body.end), 1.4 mm)
  sketch lamp_plan on xy { holes = repeat(circle(d: 5.2 mm), at: [[-36.466 mm, 6.266 mm], [-36.289 mm, -7.218 mm], [-31.292 mm, -19.744 mm], [-22.138 mm, -29.646 mm], [-10.043 mm, -35.611 mm], [3.386 mm, -36.845 mm], [16.365 mm, -33.184 mm], [27.170 mm, -25.116 mm], [34.366 mm, -13.711 mm], [36.997 mm, -0.484 mm], [34.713 mm, 12.806 mm]]) }
  lamp_holes = cut(lamp_plan)
  sketch flange_plan on xy(8.6 mm) { holes = repeat(circle(d: 7.6 mm), at: [[-36.466 mm, 6.266 mm], [-36.289 mm, -7.218 mm], [-31.292 mm, -19.744 mm], [-22.138 mm, -29.646 mm], [-10.043 mm, -35.611 mm], [3.386 mm, -36.845 mm], [16.365 mm, -33.184 mm], [27.170 mm, -25.116 mm], [34.366 mm, -13.711 mm], [36.997 mm, -0.484 mm], [34.713 mm, 12.806 mm]]) }
  flange_seats = cut(flange_plan, depth: 1.1 mm)
  sketch screw_plan on xy(10.6 mm) { holes = repeat(circle(d: 3.4 mm), at: [[-14.000 mm, -47.000 mm], [14.000 mm, -47.000 mm], [-14.000 mm, 34.000 mm], [14.000 mm, 34.000 mm]]) }
  screw_holes = cut(screw_plan)
  sketch head_plan on xy(10.6 mm) { heads = repeat(circle(d: 6.4 mm), at: [[-14.000 mm, -47.000 mm], [14.000 mm, -47.000 mm], [-14.000 mm, 34.000 mm], [14.000 mm, 34.000 mm]]) }
  heads = cut(head_plan, depth: 1.5 mm)
  sketch mark_plan on xy(10.6 mm) {
    n2 = text("2", height: 4.2 mm, font: bold, at: [-39.03 mm, 12.30 mm], align: center)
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
  }
  marks = cut(mark_plan, depth: 0.6 mm)
'''+BED,how=HOW('bezel'))
simple('bezel_marks','Bezel marks',WHITE,'''
  sketch plan on xy(10.6 mm) {
    n2 = text("2", height: 4.2 mm, font: bold, at: [-39.03 mm, 12.30 mm], align: center)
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
  }
  marks = extrude(plan, 0.6 mm, down: true)''',how=HOW('bezel'))
simple('led_piece','Single LED piece','#f2f2ee','''
  sketch tape_plan on xy { outline = rect(10.4 mm, 16.667 mm) }
  tape = extrude(tape_plan, 1.4 mm)
  sketch led_plan on tape.top { chip = rect(5 mm, 5 mm) }
  chip = extrude(led_plan, 1.6 mm)''',mat='PETG',how=B('One LED cut from the WS2812B strip, Jaycar XC4390'))
simple('horizon_base','Horizon backplate',BLACK,'''
  sketch plan on xy(4.6 mm) { outline = circle(r: 31.4 mm) }
  disc = extrude(plan, 1.6 mm)
  sketch boss_plan on xy { outline = circle(d: 16 mm) }
  boss = extrude(boss_plan, 5 mm)
  sketch hole_plan on xy { hole = circle(d: 3.4 mm) }
  pivot = cut(hole_plan)'''+BED)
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
  sketch plan on xy { outline = rect(90 mm, 57 mm, corner: 6 mm) }
  plate = extrude(plan, 2 mm, down: true)
  sketch lip_plan on xy { lip = rect(63.2 mm, 53.2 mm, corner: 2 mm) - rect(59.6 mm, 49.6 mm, corner: 1 mm) }
  lip = extrude(lip_plan, 2 mm)
  screws = hole(plate.end, at: [[-37 mm, 0], [37 mm, 0]], d: 3.4 mm)
  frame print_bed = place(origin: [0, 0, -2 mm], z: [0, 0, -1], x: [1, 0, 0])''')
def barpart(n,t,strip,ears,ln,cy):
    e='['+', '.join(f'[{x} mm, {y:.2f} mm]' for x,y in ears)+']'
    side=any(x for x,_ in ears)
    simple(n,t,CREAM,f'''
  param strip_t = 3.5 mm in 2.5..5 mm "LED strip thickness"
  sketch bar_plan on xy {{ outline = rect(13 mm, {ln:.2f} mm, corner: 2 mm){' + repeat(rect(12 mm, 9 mm, corner: 2 mm), at: ['+', '.join(f'[{x-1.4:.1f} mm, {y:.2f} mm]' for x,y in ears)+'])' if side else ''} }}
  bar = extrude(bar_plan, 2.4 mm)
  // Spacers keep the strip from being crushed against the deck.
  sketch spacer_plan on xy(2 mm) {{ spacers = repeat(circle(d: 7 mm), at: {e}) }}
  spacers = extrude(spacer_plan, strip_t + 0.4 mm)
  sketch hole_plan on xy {{ holes = repeat(circle(d: 3.4 mm), at: {e}) }}
  holes = cut(hole_plan){BED}''')
barpart('bar_side','Side strip bar',0,[(0,-4*50/3),(0,4*50/3)],143,Y(5))
ce=[(11.2,Y(k)-Y(5)) for k in(-0.5,5,7,9)]
barpart('bar_spine','Spine strip bar',0,ce,185,Y(5))
# runway
simple('runway','Runway half',SAGE,'''
  param length = 141.2 mm in 120..150 mm "Length of each half"
  param lane = 52 mm in 45..54 mm "Track strip width"
  sketch plan on xy { outline = rect(145.4 mm, length, center: [0, length / 2]) - circle(d: 16 mm, center: [0, length / 2]) }
  plate = extrude(plan, 4 mm)
  sketch lane_plan on xy(4 mm) { lanes = repeat(rect(lane, length + 2 mm, center: [0, length / 2]), at: [[-44.5 mm, 0], [44.5 mm, 0]]) }
  lanes = cut(lane_plan, depth: 1.4 mm)'''+BED,how='  made by print(walls: 3, infill: 20, multicolor: true, piece: "runway")\n  or made by print(process: "SLS"), material "PA12"\n')
simple('runway_marks','Runway marks',CREAM,'''
  param length = 141.2 mm in 120..150 mm "Length of each half"
  sketch plan on xy { dashes = repeat(rect(4 mm, 14 mm), at: row(from: [0, 17 mm], to: [0, length - 17 mm], count: 4)) }
  marks = extrude(plan, 0.8 mm)''',how='  made by print(walls: 3, infill: 20, multicolor: true, piece: "runway")\n  or made by print(process: "SLS"), material "PA12"\n')
LIDMARK='marks = text("TANDEM", height: 17 mm, font: bold, at: [0, 214 mm], align: center) + rect(96 mm, 2 mm, center: [0, 203 mm]) + repeat(rect(5 mm, 20 mm), at: [[0, 22 mm], [0, 58 mm], [0, 94 mm], [0, 126 mm]])'
BASEH=45.2
simple('base','Storage base',SAGE,'''
  param half: count = 0 in 0..1 "0 = near half, 1 = far half"
  param height = 45.2 mm in 39..52 mm "Height"
  param wall = 3 mm in 2.4..4 mm "Wall and floor thickness"
  sketch plan on xy { outline = rect(199 mm, 290 mm, center: [0, 145 mm], corner: 8 mm) }
  block = extrude(plan, height)
  hollow = shell(open: block.top, wall: wall)
  // Blocks at both ends carry the runway plates and, lower down, the token bins.
  sketch plate_rest_plan on xy(1 mm) { rests = repeat(rect(14 mm, 9 mm), at: [[-60 mm, 6.5 mm], [0, 6.5 mm], [60 mm, 6.5 mm], [-60 mm, 283.5 mm], [0, 283.5 mm], [60 mm, 283.5 mm]]) }
  plate_rests = extrude(plate_rest_plan, height - 9 mm)
  sketch bin_rest_plan on xy(1 mm) { rests = repeat(rect(23 mm, 9 mm), at: [[-85.5 mm, 6.5 mm], [85.5 mm, 6.5 mm], [-85.5 mm, 283.5 mm], [85.5 mm, 283.5 mm]]) & rect(198 mm, 289 mm, center: [0, 145 mm], corner: 7.5 mm) }
  bin_rests = extrude(bin_rest_plan, height - 19.2 mm)
  // Side brackets carry the crossbar and take the bolts that join the halves.
  sketch bracket_plan on xy(1 mm) { brackets = repeat(rect(7.5 mm, 24 mm), at: [[-93.75 mm, 145 mm], [93.75 mm, 145 mm]]) }
  brackets = extrude(bracket_plan, height - 19.6 mm)
  sketch channel_plan on xy(height - 18.6 mm) { channel = rect(193 mm, 14.6 mm, center: [0, 145 mm]) }
  channel = cut(channel_plan, depth: 3.6 mm)
  sketch bolt_plan on xz(-145 mm) { bolts = repeat(circle(d: 3.4 mm), at: [[-93.4 mm, 8 mm], [93.4 mm, 8 mm], [-93.4 mm, 17 mm], [93.4 mm, 17 mm]]) }
  joint_bolts = cut(bolt_plan, depth: 14 mm, both: true)
  // A thin plate glued in this step ties the floor together.
  sketch tie_plan on xy(wall) { step = rect(176 mm, 40 mm, center: [0, 145 mm]) }
  tie_step = cut(tie_plan, depth: 1.4 mm)
  sketch gate_plan on xy(height) { gates = repeat(rect(57 mm, 8 mm), at: [[-44.5 mm, 1.5 mm], [44.5 mm, 1.5 mm]]) }
  gates = cut(gate_plan, depth: 5.6 mm)
  sketch near_boss_plan on xz(-72 mm) { pads = polygon([[-99 mm, 28.2 mm], [-102.7 mm, 32.2 mm], [-102.7 mm, 42.2 mm], [-99 mm, 42.2 mm]]) + polygon([[99 mm, 28.2 mm], [102.7 mm, 32.2 mm], [102.7 mm, 42.2 mm], [99 mm, 42.2 mm]]) }
  near_bosses = extrude(near_boss_plan, 10 mm, both: true)
  sketch near_pivot_plan on yz { hole = circle(d: 2.7 mm, center: [72 mm, 37.2 mm]) }
  near_pivots = cut(near_pivot_plan, depth: 230 mm, both: true)
  sketch far_boss_plan on xz(-200 mm) { pads = polygon([[-99 mm, 28.2 mm], [-102.7 mm, 32.2 mm], [-102.7 mm, 42.2 mm], [-99 mm, 42.2 mm]]) + polygon([[99 mm, 28.2 mm], [102.7 mm, 32.2 mm], [102.7 mm, 42.2 mm], [99 mm, 42.2 mm]]) }
  far_bosses = extrude(far_boss_plan, 10 mm, both: true)
  sketch far_pivot_plan on yz { hole = circle(d: 2.7 mm, center: [200 mm, 37.2 mm]) }
  far_pivots = cut(far_pivot_plan, depth: 230 mm, both: true)
  foot_edge = chamfer(edges(block.bottom, block.sides), 1 mm)
  seam = split(by: xz(-145 mm), half: 1 - half)
  frame pin_right = place(origin: [106.3 mm, [72 mm, 200 mm][half], 37.2 mm], z: [1, 0, 0], x: [0, 1, 0])
  frame pin_left = place(origin: [-106.3 mm, [72 mm, 200 mm][half], 37.2 mm], z: [-1, 0, 0], x: [0, 1, 0])''')
simple('tie','Floor tie plate',SAGE,'''
  sketch plan on xy { outline = rect(175.4 mm, 39.4 mm) }
  plate = extrude(plan, 1.4 mm)''')
simple('crossbar','Crossbar',SAGE,'''
  // Lifts out, so flat parts can lie across the whole base.
  sketch side_view on xz { outline = rect(192 mm, 4 mm, center: [0, 2 mm]) + rect(145 mm, 14.2 mm, center: [0, 7.1 mm]) }
  bar = extrude(side_view, 14 mm, both: true)''')
def tray(n,title,cells):
    simple(n,title,CREAM,'''
  param length = 141.2 mm in 120..150 mm "Length"
  param height = 18.2 mm in 14..24 mm "Height"
  // rough: bin sizes are guesses. Measure your tokens.
  sketch plan on xy { outline = rect(22.6 mm, length, center: [0, length / 2], corner: 4 mm) }
  body = extrude(plan, height)
  sketch bin_plan on xy(height) { bins = @C@ }
  bins = cut(bin_plan, depth: height - 1.8 mm)
  // The console's rubber feet drop into these sockets when the box is closed.
  sketch socket_plan on xy(height) { socket = circle(d: 13 mm, center: [0, length / 2]) }
  socket = cut(socket_plan, depth: 4.8 mm)'''.replace('@C@',cells))
def cellrow(c): return ' + '.join(f'rect(19.4 mm, {b-a:.2f} mm, center: [0, {(a+b)/2:.2f} mm], corner: 3.4 mm)' for a,b in c)
tray('bin_long','Long token bin',cellrow([(1.6,62),(79.2,139.6)]))
tray('bin_split','Divided token bin',cellrow([(1.6,31),(32.6,62),(79.2,108.6),(110.2,139.6)]))
simple('lid','Lid',SAGE,'''
  param half: count = 0 in 0..1 "0 = front half, 1 = back half"
  param height = 25.4 mm in 24..40 mm "Height, with a 5 mm lip"
  param wall = 2.4 mm in 2..4 mm "Wall and top thickness"
  sketch plan on xy { outline = rect(205.4 mm, 296.4 mm, center: [0, 145 mm], corner: 11 mm) }
  block = extrude(plan, height)
  hollow = shell(open: block.bottom, wall: wall)
  // These pads stand on the deck and take the latch screws.
  sketch pad_plan on xy(5 mm) { pads = repeat(rect(5 mm, 12 mm), at: [[-98.8 mm, 72 mm], [98.8 mm, 72 mm], [-98.8 mm, 200 mm], [98.8 mm, 200 mm]]) }
  pads = extrude(pad_plan, height - 6 mm)
  sketch flange_plan on xy(10 mm) { flanges = repeat(rect(50 mm, 6.4 mm), at: [[-50 mm, 145 mm], [50 mm, 145 mm]]) }
  flanges = extrude(flange_plan, height - 11 mm)
  sketch bolt_plan on xz(-145 mm) { bolts = repeat(circle(d: 3.4 mm), at: [[-65 mm, 16 mm], [-35 mm, 16 mm], [35 mm, 16 mm], [65 mm, 16 mm]]) }
  bolts = cut(bolt_plan, depth: 10 mm, both: true)
  sketch pin_plan on yz { holes = repeat(circle(d: 2.7 mm), at: [[72 mm, 13 mm], [200 mm, 13 mm]]) }
  pin_holes = cut(pin_plan, depth: 230 mm, both: true)
  sketch mark_plan on xy(height) { @MARK@ }
  marks = cut(mark_plan, depth: 0.6 mm)
  top_edge = chamfer(edges(block.top, block.sides), 1 mm)
  seam = split(by: xz(-145 mm), half: 1 - half)
  frame pin_right = place(origin: [106.3 mm, [72 mm, 200 mm][half], 13 mm], z: [1, 0, 0], x: [0, 1, 0])
  frame pin_left = place(origin: [-106.3 mm, [72 mm, 200 mm][half], 13 mm], z: [-1, 0, 0], x: [0, 1, 0])
  frame print_bed = place(origin: [0, 0, height], z: [0, 0, 1], x: [1, 0, 0])'''.replace('@MARK@',LIDMARK),how='  made by print(walls: 3, infill: 20, multicolor: true, piece: "lid")\n  or made by print(process: "SLS"), material "PA12"\n')
simple('lid_marks','Lid marks',CREAM,'''
  param half: count = 0 in 0..1 "0 = front half, 1 = back half"
  param height = 25.4 mm in 24..40 mm "Lid height"
  sketch plan on xy(height) { @MARK@ }
  marks = extrude(plan, 0.6 mm, down: true)
  seam = split(by: xz(-145 mm), half: 1 - half)'''.replace('@MARK@',LIDMARK),how='  made by print(walls: 3, infill: 20, multicolor: true, piece: "lid")\n  or made by print(process: "SLS"), material "PA12"\n')
simple('latch','Side latch',GOLD,'''
  // Turning it hooks the lid and the storage base at the same time.
  sketch plan on yz {
    body = circle(d: 16 mm) + rect(11 mm, 52 mm) + polygon([[8.370 mm, 33.572 mm], [6.127 mm, 34.053 mm], [3.857 mm, 34.384 mm], [1.570 mm, 34.564 mm], [-0.725 mm, 34.592 mm], [-3.016 mm, 34.468 mm], [-5.293 mm, 34.193 mm], [-7.548 mm, 33.767 mm], [-9.769 mm, 33.192 mm], [-11.947 mm, 32.472 mm], [-14.073 mm, 31.609 mm], [-9.518 mm, 21.377 mm], [-8.080 mm, 21.961 mm], [-6.607 mm, 22.448 mm], [-5.105 mm, 22.836 mm], [-3.580 mm, 23.125 mm], [-2.039 mm, 23.311 mm], [-0.490 mm, 23.395 mm], [1.061 mm, 23.376 mm], [2.608 mm, 23.254 mm], [4.144 mm, 23.030 mm], [5.661 mm, 22.705 mm]]) + polygon([[-8.370 mm, -33.572 mm], [-6.127 mm, -34.053 mm], [-3.857 mm, -34.384 mm], [-1.570 mm, -34.564 mm], [0.725 mm, -34.592 mm], [3.016 mm, -34.468 mm], [5.293 mm, -34.193 mm], [7.548 mm, -33.767 mm], [9.769 mm, -33.192 mm], [11.947 mm, -32.472 mm], [14.073 mm, -31.609 mm], [9.518 mm, -21.377 mm], [8.080 mm, -21.961 mm], [6.607 mm, -22.448 mm], [5.105 mm, -22.836 mm], [3.580 mm, -23.125 mm], [2.039 mm, -23.311 mm], [0.490 mm, -23.395 mm], [-1.061 mm, -23.376 mm], [-2.608 mm, -23.254 mm], [-4.144 mm, -23.030 mm], [-5.661 mm, -22.705 mm]])
    slots = polygon([[0.000 mm, 30.800 mm], [-1.505 mm, 30.763 mm], [-3.006 mm, 30.653 mm], [-4.499 mm, 30.470 mm], [-5.982 mm, 30.213 mm], [-7.451 mm, 29.885 mm], [-8.902 mm, 29.485 mm], [-10.332 mm, 29.015 mm], [-11.737 mm, 28.476 mm], [-13.114 mm, 27.869 mm], [-14.460 mm, 27.195 mm], [-12.770 mm, 24.016 mm], [-11.581 mm, 24.611 mm], [-10.365 mm, 25.148 mm], [-9.124 mm, 25.624 mm], [-7.862 mm, 26.039 mm], [-6.580 mm, 26.392 mm], [-5.283 mm, 26.682 mm], [-3.973 mm, 26.908 mm], [-2.654 mm, 27.070 mm], [-1.329 mm, 27.168 mm], [0.000 mm, 27.200 mm]]) + circle(d: 3.6 mm, center: [0.000 mm, 29.000 mm]) + polygon([[-0.000 mm, -30.800 mm], [1.505 mm, -30.763 mm], [3.006 mm, -30.653 mm], [4.499 mm, -30.470 mm], [5.982 mm, -30.213 mm], [7.451 mm, -29.885 mm], [8.902 mm, -29.485 mm], [10.332 mm, -29.015 mm], [11.737 mm, -28.476 mm], [13.114 mm, -27.869 mm], [14.460 mm, -27.195 mm], [12.770 mm, -24.016 mm], [11.581 mm, -24.611 mm], [10.365 mm, -25.148 mm], [9.124 mm, -25.624 mm], [7.862 mm, -26.039 mm], [6.580 mm, -26.392 mm], [5.283 mm, -26.682 mm], [3.973 mm, -26.908 mm], [2.654 mm, -27.070 mm], [1.329 mm, -27.168 mm], [-0.000 mm, -27.200 mm]]) + circle(d: 3.6 mm, center: [-0.000 mm, -29.000 mm])
    outline = body - slots - circle(d: 3.4 mm)
  }
  plate = extrude(plan, 3 mm)
  frame pivot = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 1, 0])''')
simple('game_flat','Boards, booklets and screens','#8d7b5c','''
  // rough: a stand-in for your flat game parts. It isn't printed.
  param width = 178 mm in 120..180 mm "Width"
  param length = 250 mm in 150..268 mm "Length"
  param thick = 11.5 mm in 2..20 mm "Stack height"
  sketch plan on xy { outline = rect(width, length) }
  stack = extrude(plan, thick)''',mat='Greyboard" (density: 700 kg/m3) //',how='  bought\n  designation "From your copy of the game"\n')
simple('strip_stack','Spare track strips','#27405f','''
  // rough: a stand-in for three spare strips. It isn't printed.
  sketch plan on xy { outline = rect(51 mm, 203 mm) }
  stack = extrude(plan, 6 mm)''',mat='Greyboard" (density: 700 kg/m3) //',how='  bought\n  designation "From your copy of the game"\n')
for f in('game_flat','strip_stack'):
    q=P+f'/{f}.part.txt'; x=open(q).read().replace(' //"',''); open(q,'w').write(x)
def guide(n,title,y0,y1,holes,stop):
    simple(n,title,CREAM,f'''
  param lane = 52 mm in 45..54 mm "Track strip width"
  param gap = 3.2 mm in 2.4..4 mm "Height of the track slot"
  sketch plan on xy {{ outline = rect(lane + 4 mm, {y1-y0} mm, center: [0, {(y0+y1)/2} mm]) }}
  body = extrude(plan, gap + 1.6 mm)
  sketch slot_plan on body.top {{ slot = rect(lane + 0.6 mm, {y1-y0+(0 if stop else 4)} mm, center: [0, {(y0+y1)/2+(2 if stop else 0)} mm]) }}
  slot = cut(slot_plan, depth: gap)
  sketch peg_plan on xy {{ holes = repeat(circle(d: 5.8 mm), at: {holes}) }}
  peg_holes = cut(peg_plan)'''+BED)
guide('guide_front','Track guide, front',22,156,'[[22.5 mm, 62 mm], [-22.5 mm, 62 mm], [0, 132.5 mm]]',True)
guide('guide_back','Track guide, back',156.2,290,'[[22.5 mm, 180 mm], [-22.5 mm, 180 mm], [22.5 mm, 268 mm], [-22.5 mm, 268 mm]]',False)
simple('keyswitch','Mini key switch','#c9ccd0','''
  // rough: 12 mm barrel, 28 mm deep. Origin is the deck's underside.
  sketch barrel_plan on xy(5 mm) { outline = circle(d: 11.8 mm) }
  barrel = extrude(barrel_plan, 27 mm, down: true)
  sketch face_plan on xy(3 mm) { outline = circle(d: 16 mm) }
  face = extrude(face_plan, 4 mm)
  sketch nut_plan on xy { outline = ngon(6, across: 15 mm) }
  nut = extrude(nut_plan, 2.4 mm, down: true)''',mat='1018 steel',how='  bought\\n  designation "Mini locking key switch, 12 mm hole, Jaycar SM1034 (confirm it latches)"\\n'.replace('\\\\n','\\n'))
simple('key','Switch key','#d9dce0','''
  // The origin is on the barrel's face.
  sketch bow_plan on xz { bow = slot(from: [0, 13 mm], to: [0, 15 mm], width: 13 mm) + rect(5 mm, 9 mm, center: [0, 4.5 mm]) - circle(d: 3.4 mm, center: [0, 17 mm]) }
  bow = extrude(bow_plan, 2 mm, both: true)''',mat='1018 steel',how='  bought\\n  designation ""\\n'.replace('\\\\n','\\n'))
# bought
B=lambda d:f'  bought\n  designation "{d}"\n'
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
simple('lever','Switch lever','#d9dce0','''
  // The origin is the pivot inside the bush.
  sketch rod_plan on xy(2.6 mm) { outline = circle(d: 2.8 mm) }
  rod = extrude(rod_plan, 9.4 mm)
  crown = fillet(edges(rod.end), 1 mm)
  frame pivot = place(origin: [0, 0, 0], z: [-1, 0, 0], x: [0, 1, 0])''',mat='1018 steel',how='  bought\n  designation ""\n')
t=open(P+'/nano.part.txt').read().replace('material "FR4" (density: 1850 kg/m3) //"','material "FR4" (density: 1850 kg/m3)'); open(P+'/nano.part.txt','w').write(t)
simple('battery','Battery holder with cells','#3a3d40','''
  // rough: outside size of a common 3 x AA flat holder.
  sketch plan on xy { outline = rect(58 mm, 48 mm, corner: 2 mm) }
  tray = extrude(plan, 6 mm)
  sketch cells_plan on yz { cells = repeat(circle(d: 14.2 mm), at: [[-15.4 mm, 7.6 mm], [0, 7.6 mm], [15.4 mm, 7.6 mm]]) }
  cells = extrude(cells_plan, 50 mm, both: true)''',mat='Battery holder" (density: 1700 kg/m3) //',how=B('3 x AA flat holder with leads'))
t=open(P+'/battery.part.txt').read().replace(' //"',''); open(P+'/battery.part.txt','w').write(t)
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
simple('foot','Rubber foot','#3a3a3a','''
  sketch plan on xy { outline = circle(d: 12 mm) }
  foot = extrude(plan, 4 mm, down: true)''',mat='Rubber" (density: 1200 kg/m3) //',how=B('Self-adhesive rubber foot, about 12 x 4 mm'))
t=open(P+'/foot.part.txt').read().replace(' //"',''); open(P+'/foot.part.txt','w').write(t)
for f,nm in(('deck','panel'),('trim','panel')):
    q=P+f'/{f}.part.txt'; x=open(q).read().replace('"@"',f'"{nm}"'); open(q,'w').write(x)
# assembly
A=['partdown 3','assembly "Tandem two-seat dice console" {','  param packed: count = 0 in 0..1 "0 = set up to play, 1 = closed box"']; J=[]; n=0
def put(use,file,places,args='',rot=False,joint=None,inner=None):
    global n
    c=len(places)
    A.append(f'  use {use} = {"assembly" if inner else "part"}("{file}.{"asm" if inner else "part"}"{args}{f", copies: {c}" if c>1 else ""})')
    for i,(x,y,z) in enumerate(places):
        n+=1; r='-1' if rot else '1'
        J.append(f'  frame f{n} = place(origin: [{x:.3f} mm, {y:.3f} mm, {z:.3f} mm], z: [0, 0, 1], x: [{r}, 0, 0])')
        me=use+(f'[{i}]' if c>1 else '')+(f'.{inner}' if inner else '')
        J.append(f'  joint {joint} = revolute(f{n}, {me}.base, limit: -60..60 deg, at: 0 deg, same_way: true)' if joint=='tilt' else
          (f'  joint {joint} = prismatic({joint}_way, {me}.base, limit: 0..190 mm, at: {"40" if "g" in use else "100"} mm, same_way: true)' if joint else f'  joint j{n} = fixed(f{n}, {me}.base, same_way: true)'))
def sub(f,t,a,b,z):
    w(f+'.asm',f'partdown 3\nassembly "{t}" {{\n  use {a}\n  use {b}\n  frame top = place(origin: [0, 0, {z} mm], z: [0, 0, 1], x: [1, 0, 0])\n  joint on_top = fixed(top, {b.split()[0]}.base, same_way: true)\n}}')
def ev(l): return [(x,eval(y.replace(' mm','').replace('row0','21').replace('pitch','(50/3)')) ) for x,y in l]
for h,nm in((0,'front'),(1,'back')):
    put('case_'+nm,'case',[(0,0,0)],f', half: {h}')
    sub('panel_'+nm,'Panel '+nm,f'deck = part("deck.part", half: {h})',f'trim = part("trim.part", half: {h})',3); put('panel_'+nm,'panel_'+nm,[(0,0,H)],'',inner='deck')
for nm,ps in T: put(nm+'_tile' ,nm,[(x,y,H+1.8) for x,y in ps])
put('lenses','lens',[(x,y,H+0.1) for x,y in ev(lamps)])
for sx,s in((-1,'left'),(1,'right')):
    put('guide_front_'+s,'guide_front',[(sx*CX,0,H-4.8)]); put('guide_back_'+s,'guide_back',[(sx*CX,0,H-4.8)])
put('key_switches','keyswitch',[(x,222,H) for x in(-85.5,85.5)])
A.append('  use keys = part("key.part", copies: 2)')
for i,x in enumerate((-85.5,85.5)):
    J.append(f'  frame ky{i} = place(origin: [{x} mm - packed * {x+84.7:.1f} mm, 222 mm - packed * {222-(8+i*25)} mm, {H+7.1} mm - packed * {H+7.1+45.2-31.2:.1f} mm], z: [0, packed, 1 - packed], x: [1, 0, 0])')
    J.append(f'  joint {("power_left","power_right")[i]} = revolute(ky{i}, keys[{i}].base, limit: -90..0 deg, at: 0 deg, same_way: true)')
put('wing','wing',[(0,YC,H+3+7.4)],joint='tilt')

for q,tt in(('bezel','Horizon bezel'),('sky','Horizon sky'),('ground','Horizon ground')): sub(q+'_set',tt,f'body = part("{q}.part")',f'marks = part("{q}_marks.part")',0)
put('bezel','bezel_set',[(0,YC,H+3)],inner='body'); put('horizon_base','horizon_base',[(0,YC,H+3)]); put('sky','sky_set',[(0,YC,H+9.2)],inner='body'); put('ground','ground_set',[(0,YC,H+9.2)],inner='body')
ARC=[(-36.466, 6.266, 279.75), (-36.289, -7.218, 258.75), (-31.292, -19.744, 237.75), (-22.138, -29.646, 216.75), (-10.043, -35.611, 195.75), (3.386, -36.845, 174.75), (16.365, -33.184, 153.75), (27.17, -25.116, 132.75), (34.366, -13.711, 111.75), (36.997, -0.484, 90.75), (34.713, 12.806, 69.75)]
LED=[(-36.17, 6.215, 279.75), (-35.995, -7.16, 258.75), (-31.038, -19.584, 237.75), (-21.959, -29.406, 216.75), (-9.962, -35.322, 195.75), (3.358, -36.546, 174.75), (16.232, -32.915, 153.75), (26.95, -24.912, 132.75), (34.087, -13.599, 111.75), (36.697, -0.48, 90.75), (34.432, 12.702, 69.75)]
put('arc_lenses','lens',[(x,YC+y,H+10.7) for x,y,a in ARC])
put('bezel_screws','screw',[(x,YC+y,H+12.1) for x,y in [(-14, -47), (14, -47), (-14, 34), (14, 34)]])
A.append('  use arc_leds = part("led_piece.part", copies: 11)')
for i,(x,y,a) in enumerate(LED):
    s=180 if i%2 else 0; c,q=math.cos(math.radians(a+s)),math.sin(math.radians(a+s))
    J.append(f'  frame al{i} = place(origin: [{x} mm, {YC+y} mm, {H+3} mm], z: [0, 0, 1], x: [{c:.5f}, {-q:.5f}, 0])')
    J.append(f'  joint arc_led_{i} = fixed(al{i}, arc_leds[{i}].base, same_way: true)')
put('hatch','hatch',[(0,222,0)]); put('battery','battery',[(0,222,0.1)])
bz=H-2-3.9
put('side_bars','bar_side',[(-LX,Y(5),bz),(LX,Y(5),bz)]); put('spine_bar','bar_spine',[(0,Y(5),bz)])
put('side_strips','strip',[(-LX,Y(5),bz+2.4),(LX,Y(5),bz+2.4)]); put('spine_strip','strip',[(0,Y(5),bz+2.4)],', leds: 5')
put('toggles','toggle',[(x,y,H) for x,y in ev(tog)])
names=['gear_5','gear_3','gear_1','flap_4','flap_3','flap_2','flap_1','brake_6','brake_4','brake_2']
A.append('  use levers = part("lever.part", copies: 10)')
for i,(x,y) in enumerate(ev(tog)):
    J.append(f'  frame lv{i} = place(origin: [{x:.3f} mm, {y:.3f} mm, {H+6} mm], z: [-1, 0, 0], x: [0, 1, 0])')
    J.append(f'  joint {names[i]} = revolute(lv{i}, levers[{i}].pivot, limit: -18..18 deg, at: -18 deg, same_way: true)')
put('nano','nano',[(-67,26.1,14.5)])
put('deck_screws','screw',[(x,y,H+3) for x,y in ev(case)],', length: 10 mm')
put('bar_screws','screw',[(x,y,H+3) for x,y in ev(bar)])
put('pivot_screw','screw',[(0,YC,H+12.4)],', length: 20 mm')
put('feet','foot',[(sx*84.7,y,0) for sx in(-1,1) for y in(74,216)])
sub('runway_half','Runway half','plate = part("runway.part")','marks = part("runway_marks.part")',4)
def bput(use,file,places,inner=None,args='',flip=False):
    # Places in the storage base's own coordinates; the base moves under the console when packed.
    global n
    c=len(places)
    A.append(f'  use {use} = {"assembly" if inner else "part"}("{file}.{"asm" if inner else "part"}"{args}{f", copies: {c}" if c>1 else ""})')
    for i,(x,y,z) in enumerate(places):
        n+=1; me=use+(f'[{i}]' if c>1 else '')+(f'.{inner}' if inner else '')
        J.append(f'  frame f{n} = place(origin: [{x} mm, {y} mm + (1 - packed) * 290.6 mm, {z-4:.3f} mm - packed * {BASEH-4:.1f} mm], z: [0, 0, 1], x: [1, 0, 0])')
        J.append(f'  joint j{n} = fixed(f{n}, {me}.base, same_way: true)')
bput('base_near','base',[(0,0,0)],args=', half: 0'); bput('base_far','base',[(0,0,0)],args=', half: 1')
bput('floor_tie','tie',[(0,145,1.6)]); bput('crossbar','crossbar',[(0,145,23)])
bput('runway_near','runway_half',[(0,3.6,37.2)],inner='plate'); bput('runway_far','runway_half',[(0,145.2,37.2)],inner='plate')
bput('bins_long','bin_long',[(-84.7,3.6,27),(84.7,145.2,27)]); bput('bins_split','bin_split',[(84.7,3.6,27),(-84.7,145.2,27)])
bput('flat_parts','game_flat',[(0,145,3)]); bput('spare_strips','strip_stack',[(x,145,14.5) for x in(-52,0,52)])
for h,nm in((0,'front'),(1,'back')):
    sub('lid_'+nm,'Lid '+nm,f'lid = part("lid.part", half: {h})',f'lid_marks = part("lid_marks.part", half: {h})',0)
    A.append(f'  use lid_{nm} = assembly("lid_{nm}.asm")')
    J.append(f'  frame lid_{nm}_at = place(origin: [(1 - packed) * 216 mm, (1 - packed) * 290 mm, 21.4 mm + packed * {H-2-21.4:.1f} mm], z: [0, 0, 2 * packed - 1], x: [1, 0, 0])')
    J.append(f'  joint lid_{nm}_on = fixed(lid_{nm}_at, lid_{nm}.lid.base, same_way: true)')
A.append('  use latch_pins = part("screw.part", length: 10 mm, copies: 8)')
for i,p in enumerate(f'{a}.pin_{s}' for a in('base_near','base_far','lid_front.lid','lid_back.lid') for s in('left','right')):
    J.append(f'  joint pin{i} = fixed({p}, latch_pins[{i}].base, same_way: true)')
A.append('  use latches = part("latch.part", copies: 4)'); A.append('  use latch_pivots = part("screw.part", length: 16 mm, copies: 4)')
for i,(s,y) in enumerate((s,y) for s in(-1,1) for y in(72,200)):
    J.append(f'  frame la{i} = place(origin: [{s*102.9} mm, {y} mm, 21 mm], z: [{s}, 0, 0], x: [0, {s}, 0])')
    J.append(f'  joint latch_{i+1} = revolute(la{i}, latches[{i}].pivot, limit: -90..0 deg, at: (packed - 1) * 90 deg, same_way: true)')
    J.append(f'  frame lp{i} = place(origin: [{s*106.3} mm, {y} mm, 21 mm], z: [{s}, 0, 0], x: [0, 1, 0])')
    J.append(f'  joint latch_pivot_{i} = fixed(lp{i}, latch_pivots[{i}].base, same_way: true)')
simple('strip_blank','Your track strip','#27405f','''
  // rough: a plain stand-in for the strips from your own game. It isn't printed.
  param width = 51 mm in 40..54 mm "Width"
  param cell = 29 mm in 25..35 mm "Length of one space"
  param cells: count = 7 in 4..9 "Spaces"
  sketch plan on xy { outline = rect(width, cell * cells, center: [0, cell * cells / 2]) }
  card = extrude(plan, 2 mm)
  sketch line_plan on card.top { lines = repeat(rect(width, 0.6 mm), at: plot(i, from: 1, to: cells - 1, count: cells - 1, at: [0, i * cell])) }
  lines = cut(line_plan, depth: 0.3 mm)
  frame way = place(origin: [0, 0, 0], z: [0, -1, 0], x: [1, 0, 0])''',mat='Greyboard" (density: 700 kg/m3) //',how='  bought\n  designation "From your copy of the game"\n')
q=P+'/strip_blank.part.txt'; x=open(q).read().replace(' //"',''); open(q,'w').write(x)
for i,nm in enumerate(('approach','altitude')):
    A.append(f'  use {nm}_strip = part("strip_blank.part")')
    J.append(f'  frame {nm}_way = place(origin: [{(-CX,CX)[i]} mm + packed * {((-52,0)[i]-(-CX,CX)[i])} mm, 253 mm - packed * {253-43.5} mm, {H-3.1} mm - packed * {H-3.1+45.2-20.5:.1f} mm], z: [0, -1, 0], x: [1, 0, 0])')
    J.append(f'  joint {nm} = prismatic({nm}_way, {nm}_strip.way, limit: 0..174 mm, at: 0 mm, same_way: true)')
J=[j.replace('same_way: true)','same_way: true)') for j in J]
w('main.asm','\n'.join(A+J+['  fit deck_threads = threaded(deck_screws, case_front)','  fit deck_threads_b = threaded(deck_screws, case_back)','  fit bezel_a = threaded(bezel_screws, panel_back.deck)','  fit pins_a = threaded(latch_pins, base_near)','  fit pins_b = threaded(latch_pins, base_far)','  fit pins_c = threaded(latch_pins, lid_front.lid)','  fit pins_d = threaded(latch_pins, lid_back.lid)','  pose left_bank = [tilt: 40 deg]','}']))
