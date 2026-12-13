import json, sys
IMDEF=[0.2,0,0.2,0,0.2,0.2,0,0.2,0.2,0,0,0]
def build(values_path, asa_path):
    b=json.load(open(values_path)); a=json.load(open(asa_path))
    base={s['blueprintPath']:s for s in b['species']}
    out=[]
    for s in a['species']:
        m=dict(base.get(s['blueprintPath'],{})); m.update(s)
        out.append(m)
    return out
def conv(m):
    bp=m['blueprintPath'].split('/')[-1].split('.')[0]
    cr=None
    if m.get('colors') is not None:
        cr=[ (c.get('name') if c else None) for c in m['colors'] ]
    cr=((cr or [])+[None]*6)[:6]
    r={"n":m.get('name'),"v":m.get('variants') or [],"bp":bp,"st":m.get('fullStatsRaw'),"ds":m.get('displayedStats'),"sk":m.get('skipWildLevelStats'),
       "im":m.get('statImprintMult') or IMDEF,"tb":m.get('TamedBaseHealthMultiplier',1),"ng":bool(m.get('noGender')),"br":bool(m.get('breeding')),"cr":cr}
    return r
if __name__=="__main__":
    sp=[conv(m) for m in build(sys.argv[1],sys.argv[2])]
    json.dump(sp,open(sys.argv[3],'w'))
