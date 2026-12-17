"""AGC4 2023: a shared air volume, four light inputs and two EC treatments."""
from bisect import bisect_right
from collections import defaultdict
from copy import deepcopy
import csv
from dataclasses import replace
import hashlib
import json
from pathlib import Path
from statistics import mean, median
from math import isfinite

from greenhouse_digital_twin.crop.crop_models import DwarfTomatoCropModel
from greenhouse_digital_twin.physics.universal_microclimate import UniversalMicroclimateSimulator
from tools.agc4_pretrial_validation import (
    D0, HW, LIGHTS, STEP, VARS, calc, climate, density, observed, translate, vector,
)
from tools.agc_measured_forcing_replay import measured_forcing

ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/'docs/reports'
BOOK=ROOT/'challenge documents/ClimateTimeseries.xlsx'
FIX=REPORT/'AGC4_PRETRIAL_LEAF_AREA_20261217.csv'

def load_inputs():
    raw,_=climate(BOOK)
    def valid(r):
        return all(isinstance(r.get(k),(float,int)) and isfinite(r[k]) for k in (
            'par1','par2','par3','par4','ligth_on','t_air','rh','co2',
            'tout','rhout','iglob','parout','windsp','rain','pyrgeo',
            'scr_enrg','scr_blck','vent_lee','vent_wind','t_rail'))
    good=sorted(t for t,r in raw.items() if valid(r))
    d=good[0]
    rows=[]
    while d<=good[-1]:
        r=raw.get(d,{})
        if valid(r):
            last=r
        rows.append(replace(translate({**last,'date':d}),imputed=not valid(r)))
        d+=STEP
    return raw,good,rows

class MixedCanopy(DwarfTomatoCropModel):
    def __init__(self, lamp, zones):
        super().__init__()
        self.lamp=lamp
        self.zones=zones

    def step(self, **kw):
        o=super().step(**kw)
        # Native shared-air solver and latent heat use this same aggregate vapor flux.
        age=kw['day_elapsed']
        j=bisect_right(self.zones[0],age)-1 if self.zones else -1
        # Until a destructive observation is available, leave leaves at native LAI.
        multipliers=self.zones[1][j] if j>=0 else [1.]*8
        par=kw['par_canopy_umol']
        # Each treatment uses the same solar term; only the logged lamp fraction
        # and the fixed treatment offsets differentiate light. Native interface has
        # no separate solar channel here; the wrapper below supplies one.
        leds=self._led_rows[round(age*288)]
        solar=par-self.lamp*leds
        total=mean(o.lai * f * (
            .00075*kw['hd_gm3'] + .000016*(solar+leds*p))
            for f,p in zip(multipliers,self._zone_lamps))
        return replace(o,lai=o.lai*mean(multipliers),
                       transpiration_g_m2_s=self.k_tr*kw['growing_area_ratio']*total)

def make_engine(hw, lamps, zones):
    # Map lamp command by pre-set simulation timestamp at the call boundary.
    # Keep the native thermal/water solver unmodified, including q_LED.
    crop=MixedCanopy(hw.lamp_max_par_umol,zones) if zones else DwarfTomatoCropModel()
    if zones:
        crop._zone_lamps=lamps
    return UniversalMicroclimateSimulator(hw,crop)

def run(engine, rows, **kw):
    crop=kw.get('resume',(engine.crop,))[0]
    if isinstance(crop,MixedCanopy):
        crop._led_rows={ (i + kw['age_steps']):r.led for i,r in enumerate(rows)}
    return engine.run(rows,**kw)

def main():
    raw,good,rows=load_inputs()
    # Only the initial week is used to infer fixed offsets, not scored against climate.
    night=lambda r: r['iglob']<=2
    columns=['par'+str(i) for i in range(1,5)]
    first=[raw[t] for t in good if t<good[0]+7*288*STEP and night(raw[t])]
    lamps=tuple(median(r[k] for r in first if r['ligth_on']==1)-
                median(r[k] for r in first if r['ligth_on']==0) for k in columns)
    avg=mean(lamps)
    deviations=[]
    for i,k in enumerate(columns[:-1]):
        err=[raw[t][k]-raw[t]['par4']-raw[t]['ligth_on']*(lamps[i]-lamps[-1]) for t in good]
        deviations.append(dict(column=k,n=len(err),exact=sum(abs(x)<1e-6 for x in err),
                               max_abs=max(map(abs,err))))
    f=defaultdict(dict)
    with FIX.open(newline='',encoding='utf-8') as fd:
        for r in csv.DictReader(fd):
            f[int(r['age_days'])][(r['EC'],r['light'])]=float(r['observed_bench_LAI_mean'])/float(r['modeled_bench_LAI'])
    # Release destructive measurements only after their calendar day, with
    # no endpoint lookahead or interpolation using future leaves.
    thresholds=tuple(k+1 for k in sorted(f))
    zones=(thresholds,tuple(tuple(f[k][(ec,l)] for ec in ('EC3','EC6') for l in LIGHTS)
                            if k else tuple(f[k].values())*8 for k in sorted(f)))
    flat_zones=(thresholds,tuple((mean(a),)*8 for a in zones[1]))
    native=HW
    optical=replace(HW,lamp_max_par_umol=avg)
    proxy=replace(optical,lamp_max_elec_w_m2=HW.lamp_max_elec_w_m2*avg/HW.lamp_max_par_umol)
    modes={
        'native':(native,(),None),
        'group_PAR_only':(optical,(),None),
        'sampled_mean_LAI_only':(native,(native.lamp_max_par_umol,)*8,flat_zones),
        'group_PAR_and_mean_LAI':(optical,(avg,)*8,flat_zones),
        'group_PAR_and_zone_LAI':(optical,lamps*2,zones),
        'group_PAR_and_zone_LAI_plus_power_proxy':(proxy,lamps*2,zones),
        'group_PAR_plus_power_proxy':(proxy,(),None),
        'power_proxy_only':(replace(native,lamp_max_elec_w_m2=proxy.lamp_max_elec_w_m2),(),None),
        'group_PAR_plus_75pct_native_power':(replace(optical,lamp_max_elec_w_m2=.75*HW.lamp_max_elec_w_m2),(),None),
    }
    a0=(good[0]-D0)//STEP
    times=[good[0]+i*STEP for i in range(len(rows))]
    origins=[i for i in range(288,len(rows)-288) if times[i].hour%6==0 and times[i].minute==0
             and not any(r.imputed for r in rows[i-288:i+289])]
    indexes=set(origins)
    assert len(origins)==244
    snaps={}
    for name,(hw,pars,weights) in modes.items():
        s={}
        def capture(i,crop,mass,adj):
            if i in indexes:
                # Crop histories contain only the shared-air internal state, not future observations.
                crop_copy=deepcopy(crop,{id(crop._led_rows):{}} if isinstance(crop,MixedCanopy) else {})
                s[i]=(crop_copy,mass,adj)
        run(make_engine(hw,pars,weights),rows[:origins[-1]+1],age_steps=a0,on_state=capture)
        snaps[name]=s
    points=[]
    for i in origins:
        begin=rows[i]
        future=rows[i+1:i+289]
        driver=[replace(x,density=y.density) for x,y in zip(measured_forcing(begin,future),future)]
        per={}
        for name,(hw,pars,weights) in modes.items():
            trace=[]
            run(make_engine(hw,pars,weights),driver,initial=begin,age_steps=a0+i+1,
                resume=deepcopy(snaps[name][i]),trace=trace)
            per[name]=trace
        for h in (1,6,24):
            k=h*12-1
            y=future[k]
            points.append(dict(h=h,origin=begin.ts,target=y.ts,actual=observed(y),
                               rad=y.rad,led=y.led,yesterday=observed(rows[i+h*12-288]),
                               **{m:vector(*t[k]) for m,t in per.items()}))
    out={}
    for h in (1,6,24):
        for group,flt in (
            ('all',lambda p:True),('dark',lambda p:p['rad']<5),
            ('bright',lambda p:p['rad']>=350),
            ('lamp_on',lambda p:p['led']>0),('lamp_off',lambda p:p['led']==0)):
            z=[p for p in points if p['h']==h and flt(p)]
            if not z: continue
            out[f'{h}h_{group}']=dict(n=len(z),scores={m:calc([p['actual'] for p in z],
                                          [p[m] for p in z]) for m in (*modes,'yesterday')})
    old=json.loads((REPORT/'AGC4_PRETRIAL_VALIDATION_20261217.json').read_text(encoding='utf-8'))
    for h in (1,6,24):
        assert old['climate_scores'][str(h)]['all']['replay']==out[f'{h}h_all']['scores']['native']
    doc=dict(source_sha256=hashlib.sha256(BOOK.read_bytes()).hexdigest(),
             leaf_fixture_sha256=hashlib.sha256(FIX.read_bytes()).hexdigest(),
             one_shared_air_state=True,origins=len(origins),lamp_from_first_week=lamps,
             equal_weight_canopy_PAR=avg,
             lamp_electric_proxy_W_m2=proxy.lamp_max_elec_w_m2,
             par_channels_duplicate_offset_audit=deviations,stage_offsets_days=thresholds,
             stage_LAI_multipliers=zones[1],scores=out,points=points)
    (REPORT/'AGC4_PRETRIAL_TREATMENT_MIX_20261217.json').write_text(
        json.dumps(doc,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(lamps,avg,deviations)
    for s,b in out.items():
        print(s,b['n'],{m:[round(b['scores'][m][k]['rmse'],3) for k in VARS[:3]] for m in b['scores']})

if __name__=='__main__':
    main()

