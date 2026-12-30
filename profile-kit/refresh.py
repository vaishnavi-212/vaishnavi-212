"""Render 84 consecutive public contribution days with no third-party dependencies."""
from datetime import datetime, timezone, date, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
import os, json, math, time
ROOT=Path(__file__).resolve().parent
THEMES={
 'contour':[('#f6f5ee','#1f211e','#53554c','#22251f','#e4e3da','#f5ba00'),('#191b19','#f5f4eb','#bdbeb4','#edece1','#393c35','#ffd139')],
}
def fetch():
    query="""query($login:String!) {
       user(login:$login){contributionsCollection{
          contributionCalendar{weeks{contributionDays{date contributionCount}}}
       }}
    }"""
    req=Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':os.environ['PROFILE_OWNER']}}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'profile-activity','Content-Type':'application/json'})
    for attempt in range(3):
        try:
            with urlopen(req,timeout=25) as response:
                payload=json.load(response)
            if payload.get('errors'):raise RuntimeError(str(payload['errors']))
            weeks=payload['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
            return {day['date']:day['contributionCount'] for w in weeks for day in w['contributionDays']}
        except (OSError,RuntimeError,KeyError,ValueError,TypeError):
            if attempt==2:raise
            time.sleep(3*(attempt+1))
def series(data):
    keys=sorted(data)[-84:]
    if len(keys)!=84:raise ValueError('Expected at least 84 days')
    days=[date.fromisoformat(k) for k in keys]
    counts=[data[k] for k in keys]
    if (days[-1]-days[0]).days!=83 or not all(type(c)==int and c>=0 for c in counts):raise ValueError('Incomplete data')
    return days,counts
def render(data,style,dark):
    days,v=series(data)
    bg,fg,sub,accent,grid,secondary=THEMES[style][dark]
    peak=max(max(v),1)
    period=days[0].strftime('%d %b %Y')+' – '+days[-1].strftime('%d %b %Y')
    total=sum(v)
    def label(x,y,t,sz=16,c=sub,anchor='start',w=400):
        return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" fill="{c}" font-size="{sz}" font-weight="{w}" text-anchor="{anchor}">{t}</text>'
    a=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 334" width="1080" height="334"><title>{total} contributions, {period}</title><rect width="1080" height="334" rx="16" fill="{bg}"/>'
    a+=label(36,47,f'{total:,} contributions',29,fg,'start',700)+label(1040,45,period,19,sub,'end')+label(36,77,f'{sum(x>0 for x in v)} active days  ·  Peak of {max(v)} in one day',18)
    scale=math.ceil(peak/4)*4
    for k in range(5):
        y=277-42*k
        a+=f'<path stroke="{grid}" d="M68 {y}H1040"/>'+label(52,y+5,str(k*scale//4),15,sub,'end')
    for j,count in enumerate(v):
        x=74+957*j/83
        y=277-168*count/scale
        a+=f'<rect x="{x-4:.1f}" y="{y:.1f}" width="8" rx="2" height="{max(1,277-y):.1f}" fill="{secondary if count==peak else accent}"><title>{days[j]} · {count}</title></rect>'
        if j in (0,14,28,42,56,70,83):a+=label(round(x),309,days[j].strftime('%d %b'),16,sub,'middle')
    return a+'</svg>'
def write(data):
    for name in THEMES:
        target=ROOT/name
        if not target.is_dir():continue
        for theme,dark in [('light',0),('dark',1)]:
            (target/f'activity-{theme}.svg').write_text(render(data,name,dark),encoding='utf8')
if __name__=='__main__':
    data=fetch()
    if series(data)[0][-1]<datetime.now(timezone.utc).date()-timedelta(days=1):raise ValueError('Stale GitHub response')
    write(data)
