"""Frozen AGC4 pretrial validation. No fitting; no source workbooks written."""
import argparse, collections as c, copy, datetime as dt, hashlib, json, math, statistics as st
from dataclasses import replace
from pathlib import Path

import openpyxl
from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics.universal_microclimate import (
    EDITION_HARDWARE_SPECS, StandardizedRow, UniversalMicroclimateSimulator, _abs_hum,
)
from tools.agc_four_physics_forecast import repeat_known_day
from tools.agc_measured_forcing_replay import measured_forcing

HW = EDITION_HARDWARE_SPECS["agc4_dwarf_tomato"]
LIGHTS = ("high light", "med light", "low light", "no light")
VARS = ("T_C", "RH_pp", "AH_g_m3", "CO2_ppm")
STEP = dt.timedelta(minutes=5)
D0 = dt.datetime(2023,9,4)

def read(path, sheet):
    w=openpyxl.load_workbook(path,read_only=True,data_only=True)
    try:
        return list(w[sheet].values)
    finally:
        w.close()

def climate(path):
    header,*raw=read(path,"weather_climate")
    header=["par1" if k=="part1" else k for k in header]
    return {r[1]:dict(zip(header,r)) for r in raw if isinstance(r[1],dt.datetime)},len(raw)

def density(t, gap=25.0):
    if t<dt.datetime(2023,9,18):return 48.
    if t<dt.datetime(2023,9,22):return 36.
    if t<dt.datetime(2023,9,29):return 25.
    if t<dt.datetime(2023,10,9):return gap
    return 20.

def translate(r, light=0):
    q=lambda k: float(r[k])
    return StandardizedRow(
        ts=r["date"].isoformat(),
        t_air=q("t_air"),rh_air=q("rh"),par_in=q(f"par{light+1}"),co2_air=q("co2"),
        pipe_low=q("t_rail"),pipe_grow=0.,en_scr=q("scr_enrg")/100,blk_scr=q("scr_blck")/100,
        vent_lee=q("vent_lee")/100,vent_wind=q("vent_wind")/100,led=q("ligth_on"),
        hd_sp=0.,co2_dose=0.,density=density(r["date"]),t_out=q("tout"),rh_out=q("rhout"),
        rad=q("iglob"),par_out=q("parout"),wind=q("windsp"),rain=q("rain"),heat_em=q("pyrgeo"),
        heat_sp=0.,vent_lee_sp=0.,vent_wind_sp=0.,min_lee_vent=0.,min_pipe_temp=0.,
        en_scr_sp=0.,blk_scr_sp=0.,led_sp=0.,
    )

def calc(actual, predicted):
    out={}
    for k,vals in zip(VARS,zip(*(tuple(b-a for a,b in zip(x,y)) for x,y in zip(actual,predicted)))):
        out[k]={"rmse":math.sqrt(st.mean(v*v for v in vals)),"bias":st.mean(vals)}
    return out

def vector(t,rh,co2):
    return t,rh,_abs_hum(t,rh),co2

def observed(r):
    return vector(r.t_air,r.rh_air,r.co2_air)

def simulator():
    return UniversalMicroclimateSimulator(HW,create_crop_model("dwarf_tomato"))

def climate_test(times, rows, factory=simulator):
    snaps={}; continuous=[]
    horizons=(1,6,24)
    indexes=[i for i,t in enumerate(times) if 288<=i<len(rows)-288 and t.hour%6==0 and t.minute==0]
    indexes=[i for i in indexes if not any(r.imputed for r in rows[i-288:i+289])]
    idx=set(indexes)
    def capture(i,plant,mass,adj):
        if i in idx:snaps[i]=(copy.deepcopy(plant),mass,adj)
    sim=factory()
    sim.run(rows,trace=continuous,on_state=capture,age_steps=(times[0]-D0)//STEP)
    points=[]
    for i in indexes:
        ori=rows[i]; fut=rows[i+1:i+289]; driver=list(measured_forcing(ori,fut))
        repeat=list(repeat_known_day(rows[i-287:i+1],ori,288))
        # Density is a prescheduled intervention when replaying observed actions, not an indoor output.
        driver=[replace(x,density=y.density) for x,y in zip(driver,fut)]
        traces={}
        for name,inputs in (("replay",driver),("historical_input_forecast",repeat)):
            traces[name]=[]
            factory().run(inputs,initial=ori,age_steps=(times[i+1]-D0)//STEP,resume=copy.deepcopy(snaps[i]),trace=traces[name])
        for h in horizons:
            j=h*12; y=rows[i+j]
            points.append(dict(h=h,origin=times[i].isoformat(),target=times[i+j].isoformat(),
              light=y.rad,inside_temp=y.t_air,rail=y.pipe_low,vent=max(y.vent_lee,y.vent_wind),
              actual=observed(y),persistence=observed(ori),yesterday=observed(rows[i+j-288]),
              replay=vector(*traces["replay"][j-1]),historical_input_forecast=vector(*traces["historical_input_forecast"][j-1])))
    groups={"all":lambda x:True,"bright_350":lambda x:x["light"]>=350,
            "dark_5":lambda x:x["light"]<5,"hot_28":lambda x:x["inside_temp"]>=28,
            "rail_gt_25":lambda x:x["rail"]>25, "high_vent_50":lambda x:x["vent"]>=.5,
            "sept":lambda x:x["target"][5:7]=="09","oct_nov":lambda x:x["target"][5:7]!="09"}
    out={}
    for h in horizons:
        by={}
        for tag,include in groups.items():
            p=[x for x in points if x["h"]==h and include(x)]
            if p:
                by[tag]={"n":len(p),"days":len({x["target"][:10] for x in p}),
                    **{m:calc([x["actual"] for x in p],[x[m] for x in p])
                       for m in ("replay","historical_input_forecast","persistence","yesterday")}}
        out[h]=by
    return out,points,calc([observed(r) for r in rows[288:] if not r.imputed],
                           [vector(*x) for r,x in zip(rows[288:],continuous[288:]) if not r.imputed])

def compare_sources(local,public):
    keys=sorted(set(local)&set(public))
    fields=("tout","rhout","iglob","windsp","rain","t_air","rh","co2","t_rail","par1","par4")
    counts={}
    for k in fields:
        pairs=[(local[t][k],public[t][k]) for t in keys if isinstance(local[t].get(k),(int,float)) and isinstance(public[t].get(k),(int,float)) and math.isfinite(local[t][k]) and math.isfinite(public[t][k])]
        dif=[abs(x-y) for x,y in pairs]
        counts[k]=dict(n=len(dif),match_1e_6=sum(x<=1e-6 for x in dif),mae=st.mean(dif),maxdiff=max(dif))
    return counts

def crop_test(times, rows, raw, directory):
    harvest={}
    for i,la in [(1,17),(2,20),(3,23),(4,26)]:
        rs=[r for r in read(directory/"DestructiveHarvest.xlsx",f"Data_{i}{ {1:'st',2:'nd',3:'rd',4:'th'}[i]} DH")[4:]
            if isinstance(r[1],dt.datetime) and isinstance(r[la],(int,float))]
        d=rs[0][1]
        groups=c.defaultdict(list)
        for r in rs:groups[(str(r[6]),str(r[7])) if i>1 else ("pre-treatment","all")].append(r)
        a={}
        for (ec,light),g in groups.items():
            dens=g[0][3] if i>1 else density(d)
            a[f"{ec}|{light}"]={"n":len(g),"density":dens,"LAI":dens*st.mean(r[la] for r in g)/10000.,
                              "leaf_area_cm2":st.mean(r[la] for r in g)}
            if i==4:
                a[f"{ec}|{light}"].update(
                    fruit_FW_cluster_g=st.mean(r[24] for r in g if isinstance(r[24],(int,float))),
                    fruit_DW_cluster_g=st.mean(r[33] for r in g if isinstance(r[33],(int,float))),
                    red_count_fraction=sum(r[18] for r in g)/sum(sum(r[16:19]) for r in g))
        harvest[d.date().isoformat()]=a
    nond=c.defaultdict(list)
    _,*rr=read(directory/"CropMeasurements.xlsx","All data")
    for r in rr:
        if isinstance(r[0],dt.datetime):nond[(r[0].date().isoformat(),r[5],r[6])].append(r)
    weekly={}
    for (date,ec,light),rs in nond.items():
        heights=[r[9] for r in rs if isinstance(r[9],(int,float))]
        weekly.setdefault(date,{})[f"{ec}|{light}"]=dict(n=len(rs),height_n=len(heights),
            height_cm=st.mean(heights) if heights else None,colored_fruit_total=sum(r[47] or 0 for r in rs),
            green_fruit_total=sum(r[41] or 0 for r in rs))
    modes={}
    for k,light in enumerate(LIGHTS):
        models={}
        for gap in (20.,25.):
            plant=create_crop_model("dwarf_tomato")
            snapshots={}
            dli=0.
            for t,r in zip(times,rows):
                age=(t-D0)/dt.timedelta(days=1)
                par=raw[t][f"par{k+1}"]
                dli+=par*300e-6
                o=plant.step(t_air_c=r.t_air,hd_gm3=_abs_hum(r.t_air,100)-_abs_hum(r.t_air,r.rh_air),
                  co2_ppm=r.co2_air,par_canopy_umol=par,density=density(t,gap),
                  growing_area_ratio=HW.growing_area_ratio,day_elapsed=age,dt_s=300.)
                snapshots[t.date().isoformat()]=dict(LAI=o.lai,red_FW_g_pot=o.yield_value,
                    inferred_total_fruit_FW_g_pot=plant.fruit_dm_g_pot/.068,gdd=plant.gdd)
            models[str(gap)]=dict(cumulative_PAR_mol_m2=dli,end=snapshots[times[-1].date().isoformat()],
                by_day={d:snapshots.get(d) for d in sorted(harvest.keys()|weekly.keys())})
        modes[light]=models
    return dict(harvest=harvest,weekly=weekly,crop_observed_input=modes)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--climate",type=Path,required=True)
    p.add_argument("--official-dir",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--floor-longwave",action="store_true",help="Also run the previous frozen candidate, not part of default")
    args=p.parse_args()
    pub=args.official_dir/"ClimateTimeseries.xlsx"
    raw,n=climate(args.climate)
    public,n_pub=climate(pub)
    fields=("tout","rhout","iglob","windsp","rain","parout","pyrgeo","t_air","rh","co2","scr_enrg",
            "scr_blck","ligth_on","vent_lee","vent_wind","t_rail","par1","par2","par3","par4")
    valid=lambda r:all(isinstance(r.get(k),(int,float)) and math.isfinite(r[k]) for k in fields)
    good=sorted(t for t,r in raw.items() if valid(r))
    times=[good[0]+i*STEP for i in range((good[-1]-good[0])//STEP+1)]
    rows=[]; crop_raw={}; gaps=[]
    for t in times:
        r=raw.get(t,{})
        if valid(r):
            prior=r; row=translate(r)
        else:
            gaps.append(t)
            if t-prior["date"]>dt.timedelta(minutes=75):
                raise ValueError(f"Unexpected extended gap at {t}; split series before rerunning")
            r={**prior,"date":t}
            row=replace(translate(r),imputed=True)
        crop_raw[t]=r; rows.append(row)
    scores,points,full=climate_test(times,rows)
    crop=crop_test(times,rows,crop_raw,args.official_dir)
    ds=scores[24]["all"]
    doc=dict(provenance={str(f.name)+("_local" if f==args.climate else "_official"):
          {"size":f.stat().st_size,"sha256":hashlib.sha256(f.read_bytes()).hexdigest()} for f in
          [args.climate,pub,*[args.official_dir/x for x in ("CropMeasurements.xlsx","DestructiveHarvest.xlsx")]]},
        grid=dict(original=n,unique=len(raw),official_rows=n_pub,complete=len(good),gap_slots=[t.isoformat() for t in gaps],first=times[0].isoformat(),
        last=times[-1].isoformat()), compare_local_to_official=compare_sources(raw,public),
        climate_scores=scores, full_open_loop=full, crop=crop, points=points)
    if args.floor_longwave:
        from tools.agc3_night_pipe_candidate import clone
        engine,_,_=clone(False,radiation=True)
        alt,_,alt_full=climate_test(times,rows,lambda:engine.UniversalMicroclimateSimulator(HW,create_crop_model("dwarf_tomato")))
        doc["experimental_floor_longwave"]={"climate_scores":alt,"full_open_loop":alt_full}
    args.output.write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(doc["grid"])
    print({m:{v:round(z["rmse"],3) for v,z in d.items()} for m,d in ds.items() if isinstance(d,dict)})
if __name__=="__main__":
    main()

