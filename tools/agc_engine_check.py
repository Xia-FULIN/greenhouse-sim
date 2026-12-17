"""Compare Python replay paths and quantify JS drift in a common one-hour chamber."""
from pathlib import Path
import json
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.agc_rolling import DATA, ROOT, OUT, create_crop_model, EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator
from tools.build_four_editions_web_data import _sim_core, StandardizedRow, MicroclimateParams, IISIParams


def chamber(density):
    return [StandardizedRow(
        ts=f'2024-01-01 00:{i*5:02d}',t_air=20,rh_air=75,co2_air=520,par_in=None,
        pipe_low=0,pipe_grow=0,en_scr=0,blk_scr=0,vent_lee=0,vent_wind=0,led=0,
        hd_sp=30,co2_dose=0,density=density,t_out=12,rh_out=80,rad=0,par_out=0,
        wind=1,rain=0,heat_em=0,heat_sp=10,vent_lee_sp=30,vent_wind_sp=32,
        min_lee_vent=0,min_pipe_temp=0,en_scr_sp=0,blk_scr_sp=0,led_sp=0)
        for i in range(12)]


def compare(hw,crop,density):
    rows=chamber(density)
    trace=[]
    UniversalMicroclimateSimulator(EDITION_HARDWARE_SPECS[hw],create_crop_model(crop)).run(
        rows,closed_loop=False,trace=trace)
    _,_,data,_=_sim_core(rows,hw,crop,MicroclimateParams(),IISIParams(),None,None,False,False)
    assert round(trace[-1][0],2)==data[-1]['t_sim']
    assert round(trace[-1][1],1)==data[-1]['rh_sim']
    return trace


def run():
    results={}
    for key,n in [('agc1',2),('agc2',4.5),('agc3_exp1',25),('agc4',48)]:
        hw,crop,_=DATA[key]
        py=compare(hw,crop,n)
        js_code="""
import {createInitialState,stepGreenhouse,wFromRh} from './docs/site/js/climate_crop_engine.js';
const [cropKey,densityPlantsM2]=JSON.parse(process.argv[1]);
let s=createInitialState(new Date('2024-01-01T00:00:00Z'),'wageningen',densityPlantsM2,cropKey);
Object.assign(s,{t:20,w:wFromRh(20,75),rh:75,co2:520,pipeTempC:20});
const out=[];
for(let i=0;i<12;i++){
  s=stepGreenhouse(s,{rad:0,parOut:0,tOut:12,rhOut:80,wind:1},
    {es:0,bs:0,led:0,ventLee:0,ventWind:0,heat:0,co2DoseRate:0,fogRate:0},300,
    {cropKey,densityPlantsM2});
  out.push([s.t,s.rh,s.co2]);
}
console.log(JSON.stringify(out));
"""
        js=json.loads(subprocess.check_output(['node','--input-type=module','-e',js_code,json.dumps([crop,n])],cwd=ROOT))
        results[key]=dict(python=py,javascript=js,delta_T_1h=js[-1][0]-py[-1][0])
        print(key,py[-1],js[-1])
    (OUT/'engine_comparison.json').write_text(json.dumps(results,indent=2),encoding='utf8')

if __name__=='__main__':
    run()
