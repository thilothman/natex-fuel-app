import sys

SRC = '/tmp/natex/web/app.js'
DST = '/tmp/natex/web/app.js.new'

s = open(SRC, encoding='utf-8').read()
orig = s

ROWSTYLE = 'style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:10px"'

CARD = ('${Tn&&Xe&&Xe.role==="employee"?`<div class="card"><h2>GPS distance today</h2>'
        '<p class="note">Admin compares your GPS distance with your odometer reading. '
        'You can change this before you save Odometer Start.</p>'
        '<div ' + ROWSTYLE + '><div>Measure my GPS distance today</div>'
        '<button type="button" class="sm${GpsOn("run")?"":" ghost"}" id="gpsRun" ${b||g?"disabled":""}>${GpsOn("run")?"ON":"OFF"}</button></div>'
        '<div ' + ROWSTYLE + '><div>Show my GPS km on this screen</div>'
        '<button type="button" class="sm${GpsOn("show")?"":" ghost"}" id="gpsShow">${GpsOn("show")?"ON":"OFF"}</button></div>'
        '<p class="note">${b||g?"This is fixed for today because Odometer Start is saved.":'
        '"If you turn GPS off, today will have no GPS distance."}</p></div>`:""}'
        '\n    <div class="card"><h2>Daily entry</h2>')

HANDLERS = ('Ix(a),clearInterval(window.__mt);'
            'ie("#gpsRun")&&(ie("#gpsRun").onclick=()=>{let on=!GpsOn("run");GpsSet("run",on);'
            'ie("#gpsRun").textContent=on?"ON":"OFF";ie("#gpsRun").className="sm"+(on?"":" ghost");'
            'rt(on?"GPS distance is ON for today":"GPS distance is OFF for today")});'
            'ie("#gpsShow")&&(ie("#gpsShow").onclick=()=>{let on=!GpsOn("show");GpsSet("show",on);'
            'ie("#gpsShow").textContent=on?"ON":"OFF";ie("#gpsShow").className="sm"+(on?"":" ghost")});')

edits = [
    ('function zv(){',
     'var GpsOn=r=>{try{return localStorage.getItem("natex_gps_"+r+"_"+(Xe?Xe.uid:"")+"_"+hr())!=="0"}catch(e){return true}},'
     'GpsSet=(r,v)=>{try{localStorage.setItem("natex_gps_"+r+"_"+(Xe?Xe.uid:"")+"_"+hr(),v?"1":"0")}catch(e){}};function zv(){'),
    ('let n=()=>{if(Xe.gpsConsent&&t&&t.start!=null&&!t.leave)',
     'let n=()=>{if(Xe.gpsConsent&&GpsOn("run")&&t&&t.start!=null&&!t.leave)'),
    ('startDate:t&&t.start!=null?e:""', 'startDate:t&&t.start!=null&&GpsOn("run")?e:""'),
    ('let s=()=>m(null,null,function*(){try{let i=JSON.parse(Tn.getGps());',
     'let s=()=>m(null,null,function*(){try{if(!GpsOn("run"))return;let i=JSON.parse(Tn.getGps());'),
    ('T&&V&&V.date===hr()?(W.textContent=Math.round((te+V.km)*10)/10,',
     'T&&V&&V.date===hr()&&GpsOn("show")?(W.textContent=Math.round((te+V.km)*10)/10,'),
    ('\n    <div class="card"><h2>Daily entry</h2>', '\n    ' + CARD),
    ('Ix(a),clearInterval(window.__mt);', HANDLERS),
]

ok = True
for old, new in edits:
    n = s.count(old)
    print(('OK  ' if n == 1 else 'FAIL') + ' x%d  %s' % (n, old[:60].replace('\n', '\\n')))
    if n != 1:
        ok = False
        continue
    s = s.replace(old, new, 1)

if not ok:
    print('NOT WRITTEN')
    sys.exit(1)

open(DST, 'w', encoding='utf-8').write(s)
print('written', DST, len(orig), '->', len(s), 'delta', len(s) - len(orig))
