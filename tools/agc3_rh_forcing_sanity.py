import json
from math import sqrt
from pathlib import Path
from statistics import mean,median
from greenhouse_digital_twin.physics.agc_time import slot
from greenhouse_digital_twin.physics.universal_microclimate import EDITION_HARDWARE_SPECS, MicroclimateParams, _abs_hum, exchange_inputs
from tools.agc3_weather_timing_gate import load_agc3_weather
from tools.agc3_weather_calendar_replay import WEATHER_WORKBOOKS
from tools.agc_four_physics_forecast import DATA

S="agc3_exp2"; p=Path("docs/reports")
data=json.loads((p/"AGC3_WEATHER_CALENDAR_REPLAY_20261217.json").read_text(encoding="utf-8-sig"))
jira=load_agc3_weather(WEATHER_WORKBOOKS[S],campaign=S,release_doi="10.4121/21960932.v1").aligned(expected_sha256="7ee41e0f492ad7c5bc1d478e6015db44864a40dd25c37c4c4f0c8dca188b7451")
hw_key,_,load=DATA[S]
teams=load(causal=True,led_input="logged_command",align_clock=True)
hw=EDITION_HARDWARE_SPECS[hw_key]; params=MicroclimateParams()
verified={}
for name,(rows,_) in teams.items():
 r={slot(x.ts):x for x in rows}
 verified[name]=r
def mean_non_none(v):
 vals=[x for x in v if x is not None]
 return mean(vals) if vals else None
D=[]
for r in data["per_origin"]:
 if r["origin"]<data["cut"]:continue
 sid=r["target"]; team=r["team"]; row=verified[team][sid]; w=jira.get(row.ts)
 from dataclasses import replace
 rr=replace(row,**w.fields())
 x=exchange_inputs(hw,params,rr,(sid-min(verified[team]))/288,rr.en_scr,rr.blk_scr,rr.led,rr.vent_lee,rr.vent_wind)
 t,h=r["shifted_with_warmup"][:2]
 D.append(dict(team=team,time=w.target_slot,aligned_rad=w.fields()["rad"],indoor_par=row.par_in,
   par_error=x[0]-row.par_in if row.par_in is not None else None, par_model=x[0],led=row.led,
   abs_h_error=_abs_hum(t,h)-_abs_hum(row.t_air,row.rh_air),t_error=t-row.t_air,
   outside_t=rr.t_out, outside_rh=rr.rh_out, vent_m3_m2_h=x[2]*3600,opening=[row.vent_lee,row.vent_wind],
   blackout=row.blk_scr,screen=row.en_scr,pipe=row.pipe_low, fog_setting=row.hd_sp,
   active_recent_led=sum(j in verified[team] and verified[team][j].led>0 for j in range(sid-35,sid+1))))
def ag(g):
 if not g:return None
 return {'n':len(g),**{k:mean_non_none([x[k] for x in g]) for k in ('indoor_par','par_model','par_error','t_error','abs_h_error','outside_t','vent_m3_m2_h','led','active_recent_led')}}
out={'records':D,'all':ag(D),'bright':ag([x for x in D if x['aligned_rad']>=350]),
     'bright_no_lamp':ag([x for x in D if x['aligned_rad']>=350 and x['led']==0]),
     'dark':ag([x for x in D if x['aligned_rad']<5]),'dark_lamp_off_recent3h':ag([x for x in D if x['aligned_rad']<5 and x['active_recent_led']==0])}
(p/"AGC3_RH_FORCING_SANITY_20261217.json").write_text(json.dumps(out,indent=2)+"\n")
for k,v in out.items():
 if k!="records": print(k,v)
