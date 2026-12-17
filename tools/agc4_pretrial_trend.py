"""Score hourly trajectory shape separately from level; export independent leaf-area acceptance data."""
import argparse
import collections as c
import copy
import csv
import datetime as dt
import json
import math
import statistics as st
from dataclasses import replace
from pathlib import Path

from greenhouse_digital_twin.physics.universal_microclimate import _abs_hum
from tools.agc4_pretrial_validation import D0, STEP, climate, observed, read, simulator, translate, vector
from tools.agc_four_physics_forecast import repeat_known_day
from tools.agc_measured_forcing_replay import measured_forcing

LABELS=("T_C","RH_pp","AH_g_m3")
CUT=(.5,3.,.5)
METHODS=("replay","forecast_prior_drivers","persistence","yesterday_clock")

def grid(path):
    raw,_=climate(path)
    keys=("tout","rhout","iglob","windsp","rain","parout","pyrgeo","t_air","rh","co2",
          "scr_enrg","scr_blck","ligth_on","vent_lee","vent_wind","t_rail","par1","par2","par3","par4")
    valid=lambda r: all(isinstance(r.get(k),(int,float)) and math.isfinite(r[k]) for k in keys)
    good=sorted(t for t,r in raw.items() if valid(r))
    times=[good[0]+i*STEP for i in range((good[-1]-good[0])//STEP+1)]
    rows=[]
    for t in times:
        r=raw.get(t,{})
        if valid(r):
            prior=r
            rows.append(translate(r))
        else:
            if t-prior["date"]>dt.timedelta(minutes=75):
                raise ValueError(f"Unapproved extended gap at {t}")
            rows.append(replace(translate({**prior,"date":t}),imputed=True))
    return times, rows

def rms(vals):
    return math.sqrt(st.mean(x*x for x in vals))

def assess(path):
    times,rows=grid(path)
    origins={i for i,t in enumerate(times) if 288<=i<len(rows)-288 and t.hour%6==0 and t.minute==0
             and not any(x.imputed for x in rows[i-288:i+289])}
    snaps={}; output=[]
    def capture(i,plant,mass,adj):
        if i in origins:snaps[i]=(copy.deepcopy(plant),mass,adj)
    simulator().run(rows,on_state=capture,age_steps=(times[0]-D0)//STEP)
    for i in sorted(origins):
        ori=rows[i]; fut=rows[i+1:i+289]
        inputs=[replace(x,density=y.density) for x,y in zip(measured_forcing(ori,fut),fut)]
        past=list(repeat_known_day(rows[i-287:i+1],ori,288))
        sample=dict(origin=times[i].isoformat())
        sample["actual"]=[observed(rows[i+j]) for j in range(0,289,12)]
        sample["persistence"]=[observed(ori)]*25
        sample["yesterday_clock"]=[observed(rows[i+j-288]) for j in range(0,289,12)]
        for name,driver in zip(METHODS,(inputs,past)):
            trace=[]
            simulator().run(driver,initial=ori,age_steps=(times[i+1]-D0)//STEP,resume=copy.deepcopy(snaps[i]),trace=trace)
            sample[name]=[observed(ori)]+[vector(*trace[j-1]) for j in range(12,289,12)]
        output.append(sample)
    return output

def calc(samples, name, k):
    level=[]; shape=[]; steps=[]; correct=0; rising=0; falling=0; lost=0; flat=0
    corr=[]; peak_err=[]; ranges=[]
    cut=CUT[k]
    for win in samples:
        a=[q[k] for q in win["actual"][1:]]; b=[q[k] for q in win[name][1:]]
        ma,mb=st.mean(a),st.mean(b)
        level.extend(p-q for p,q in zip(b,a)); shape.extend((p-mb)-(q-ma) for p,q in zip(b,a))
        ra,rb=max(a)-min(a),max(b)-min(b)
        ranges.append([ra,rb])
        if ra>1e-8 and rb>1e-8:
            corr.append(st.correlation(a,b))
            peak_err.append(abs(a.index(max(a))-b.index(max(b))))
        # Between hours 1..24 for all methods; avoid baseline discontinuity at t0.
        for a0,a1,b0,b1 in zip(a,a[1:],b,b[1:]):
            da=a1-a0; db=b1-b0
            steps.append(db-da)
            if abs(da)<cut:continue
            rising+=da>0; falling+=da<0
            if abs(db)<.1*cut:flat+=1
            elif da*db>0:correct+=1
            else:lost+=1
    return dict(hourly_level_rmse=rms(level),window_centered_shape_rmse=rms(shape),change_1h_rmse=rms(steps),
          mean_real_daily_range=st.mean(x[0] for x in ranges),mean_model_daily_range=st.mean(x[1] for x in ranges),
          median_within_window_correlation=st.median(corr) if corr else None,correlation_n=len(corr),
          mean_peak_hour_difference=st.mean(peak_err) if peak_err else None,
          threshold=cut,marked_changes=rising+falling,correct_direction=correct,opposite_direction=lost,
          flat_on_marked_changes=flat,direction_accuracy=correct/(rising+falling) if rising+falling else None)

def leaf_rows(path):
    tags=("Data_1st DH","Data_2nd DH","Data_3rd DH","Data_4th DH")
    fields=(17,20,23,26)
    result=[]
    for tag,col in zip(tags,fields):
        groups=c.defaultdict(list)
        for r in read(path,tag)[4:]:
            if not (isinstance(r[1],dt.datetime) and isinstance(r[col],(float,int))):continue
            stage=r[0] if col==17 else r[2]
            key=(r[1],stage,"not assigned" if col==17 else r[6],"not assigned" if col==17 else r[7])
            dens=48 if col==17 else r[3]
            groups[key].append((dens,r[col]))
        for (d,stage,ec,light),g in groups.items():
            z=[a for _,a in g]
            vals=[n*a/1e4 for n,a in g]
            # Same date at sampling density; model crop age counted from 4 Sep and set to midnight
            # because workbook provides date, not sampling time.
            age=(d-D0).days
            dens=g[0][0]
            from greenhouse_digital_twin.crop.crop_models import create_crop_model
            ref=create_crop_model("dwarf_tomato").step(t_air_c=20,hd_gm3=0,co2_ppm=450,
                  par_canopy_umol=0,density=dens,growing_area_ratio=.31,day_elapsed=age,dt_s=300)
            result.append(dict(date=d.date().isoformat(),age_days=age,stage=stage,EC=ec,light=light,n=len(g),
                density_plants_per_bench_m2=dens,leaf_cm2_per_plant_mean=st.mean(z),
                leaf_cm2_per_plant_sd=st.stdev(z),observed_bench_LAI_mean=st.mean(vals),
                observed_bench_LAI_sd=st.stdev(vals),modeled_bench_LAI=ref.lai,sheet=tag))
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--climate",type=Path,required=True)
    ap.add_argument("--harvest",type=Path,required=True)
    ap.add_argument("--out-dir",type=Path,required=True)
    p=ap.parse_args()
    leaves=leaf_rows(p.harvest)
    out=p.out_dir
    with (out/"AGC4_PRETRIAL_LEAF_AREA_20261217.csv").open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=list(leaves[0]));w.writeheader();w.writerows(leaves)
    trajectories=assess(p.climate)
    metrics={m:{lab:calc(trajectories,m,k) for k,lab in enumerate(LABELS)} for m in METHODS}
    as_json=dict(origins=len(trajectories),
                 protocol="H+1..H+24, subtract own within-window mean for shape; repeat yesterday's indoor diurnal curve separately",
                 metrics=metrics, leaf_area=leaves)
    (out/"AGC4_PRETRIAL_TREND_20261217.json").write_text(json.dumps(as_json,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(metrics,indent=1))
if __name__=="__main__":
    main()

