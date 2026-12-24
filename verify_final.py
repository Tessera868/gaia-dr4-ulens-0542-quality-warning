#!/usr/bin/env python3
from pathlib import Path
import base64, csv, struct, xml.etree.ElementTree as ET, math, statistics as st, hashlib
ROOT=Path(__file__).resolve().parent/'data'
def table(name):
    with (ROOT/name).open() as f:
        return list(csv.DictReader(f))
def vo(name):
    r=ET.parse(ROOT/name).getroot(); ns={'t':r.tag.split('}')[0][1:]}; fields=r.findall('.//t:FIELD',ns)
    release=r.find(".//t:PARAM[@name='release']",ns).attrib['value']
    assert release==('Gaia DR4' if 'final_epoch_astrometry' in str(name) else 'Gaia DR4_RC3')
    q=r.find('.//t:TIMESYS',ns).attrib
    assert q['timeorigin']=='2455197.5' and q['timescale']=='TCB'
    S=base64.b64decode(r.find('.//t:STREAM',ns).text)
    J=0; fmt={'long':'q','double':'d','float':'f','short':'h','boolean':'c'}
    rows={}
    def read(code,n):
        nonlocal J
        out=struct.unpack_from('>'+str(n)+code,S,J);J+=struct.calcsize('>'+str(n)+code);return out
    while J<len(S):
        flags=read('B',(len(fields)+7)//8); row={}
        for i,f in enumerate(fields):
            a=f.attrib
            n=read('I',1)[0] if a.get('arraysize')=='*' else int(a.get('arraysize',1))
            vals=read(fmt[a['datatype']],n)
            if a['datatype']=='boolean':
                vals=tuple({b'T':True,b'F':False,b'1':True,b'0':False,b'?':None,b' ':None}[v] for v in vals)
            if flags[i//8]&(128>>(i%8)): val=None
            else: val=vals if 'arraysize' in a else vals[0]
            row[a['name']]=val
        k=row['transit_id']; assert isinstance(k,int) and k not in rows
        assert 'source_id' in row and isinstance(row['source_id'],int)
        pp=r.find(".//t:PARAM[@name='source_id']",ns)
        expect=int(pp.attrib['value']) if pp is not None else (4104566486788897024 if 'primary_final' in str(name) else 4104566486788896896)
        assert row['source_id']==expect
        rows[k]=row
    assert J==len(S)
    return rows
def val(x):
    return float(x) if x not in ['',None] else math.nan
def median(vals):
    vals=[i for i in vals if math.isfinite(i)];return st.median(vals) if vals else math.nan
def circ(vals,k=1):
    vals=[math.radians(x*k) for x in vals if math.isfinite(x)]
    return math.degrees(math.atan2(sum(math.sin(x) for x in vals),sum(math.cos(x) for x in vals)))/k%(360/k)
def D(a,b):return abs((a-b+180)%360-180)
import ast
primary_id=4104566486788897024
secondary_id=4104566486788896896
p,s=sorted(table('TAP_live_main_pair.csv'),key=lambda r:-int(r['source_id']))
assert [int(p['source_id']),int(s['source_id'])]==[primary_id,secondary_id]
a,b,c,d=map(math.radians,[float(p['ra']),float(p['dec']),float(s['ra']),float(s['dec'])])
X=math.cos(d)*math.sin(c-a); Y=math.cos(b)*math.sin(d)-math.sin(b)*math.cos(d)*math.cos(c-a); Z=math.sin(b)*math.sin(d)+math.cos(b)*math.cos(d)*math.cos(c-a)
sep=math.degrees(math.atan2(math.hypot(X,Y),Z))*3600000; pa=math.degrees(math.atan2(X,Y))%360
east=sep*math.sin(math.radians(pa));north=sep*math.cos(math.radians(pa))
de,dn,dp=[float(s[k])-float(p[k]) for k in ('pmra','pmdec','parallax')]
g1,g2=map(float,[p['phot_g_mean_mag'],s['phot_g_mean_mag']]);gsum=g1-2.5*math.log10(1+10**(-0.4*(g2-g1)))
print('main catalogue pair: separation mas',sep,'PA deg',pa,'combined G',gsum)
assert abs(sep-442.37719)<.001 and abs(gsum-17.21085895)<1e-7
A={primary_id:vo('primary_final_epoch_astrometry.xml'),secondary_id:vo('secondary_final_epoch_astrometry.xml')}
assert [len(A[x]) for x in A]==[62,65]
shared=set(A[primary_id])&set(A[secondary_id]);blends=[{t for t,r in A[k].items() if r['blended'] is True} for k in A]
assert len(shared)==47 and len(blends[0])==13 and blends[0]==blends[1]
print('shared astrometric IDs',len(shared),'identical blended IDs',len(blends[0]))
rows=table('live_pair.csv'); result={}; positives=[]
for sid,base,expect in [(primary_id,g1,[8,0,0,43]),(secondary_id,g2,[2,0,0,21])]:
    r=[x for x in rows if int(x['source_id'])==sid]; r.sort(key=lambda x:float(x['g_obs_time']))
    ids={int(x['transit_id']) for x in r};assert len(ids)==len(r);result[sid]=ids
    counts=[0]*4; static=[0]*4; detail=[]
    for x in r:
        t=int(x['transit_id']); ar=A[sid][t]; th=math.radians(circ(ar['scan_pos_angle']));dt=(float(x['g_obs_time'])+2455197.5-2451545)/365.25+2000-2017.5
        proj=abs((east+de*dt)*math.sin(th)+(north+dn*dt)*math.cos(th)+dp*ar['parallax_factor_al'])
        proj0=abs(east*math.sin(th)+north*math.cos(th));high=float(x['g_mag'])<base-.45
        for pred,counts_ in [(proj<58.9,counts),(proj0<58.9,static)]: counts_[(0 if pred else 2)+(0 if high else 1)]+=1
        if high:
            assert t in blends[0] and ar['blended'] is True and ar['multipeak'] is False
            flags=ast.literal_eval(x['phot_ccd_proc_flags']);excluded=sum(bool(f&192) for f in flags[1:10]);positives.append(t)
            detail.append((t,float(x['g_obs_time'])+55197,float(x['g_mag']),proj,excluded))
    assert counts==expect and static==expect,(sid,counts,static)
    print(sid,'TP FP FN TN',counts,'static',static,'bright observations (ID, BJD_TCB-minus-2400000.5, G, AL_mas, AF_excluded)',detail)
assert not(result[primary_id]&result[secondary_id]); assert len(positives)==10 and len(set(positives))==10
print('PASS: 74 photometric FoVs, 10 high observations, 64 other; all 10 are shared astrometric blended detections; photometry assigned to distinct source IDs.')
