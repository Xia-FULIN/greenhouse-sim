"""Isolate lettuce physiology under measured climate. Diagnostic, not a forecast."""
from pathlib import Path
from statistics import mean
import sys
import openpyxl
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.agc_rolling import DATA, LETTUCE, OUT
from tools.agc_report import write
from greenhouse_digital_twin.crop.crop_models import LettuceCropModel


def harvest(path):
    wb=openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows=[r for r in wb['Final Harvest'].values if isinstance(r[0],(int,float))
          and isinstance(r[3],(int,float)) and r[3]>10]
    wb.close()
    pairs=[r for r in rows if isinstance(r[6],(int,float)) and r[6]>0]
    return dict(n=len(rows),dry_n=len(pairs),fresh=mean(r[3] for r in rows),
                dry=mean(r[6] for r in pairs) if pairs else None,
                fraction=sum(r[6] for r in pairs)/sum(r[3] for r in pairs) if pairs else None,
                tip_mean=mean(r[2] for r in rows),class_a=sum(str(r[8]).lower()=='x' for r in rows)/len(rows))


def biomass(rows,k):
    plant=LettuceCropModel(k_yield=k)
    co2,par=420.,0.
    for r in rows:
        if r.co2_air is not None and 250<=r.co2_air<=1800:
            co2=r.co2_air
        if r.par_in is not None and r.par_in>=0:
            par=r.par_in
        # HD affects water flux only in the current isolated growth equations.
        plant.step(t_air_c=r.t_air,hd_gm3=0,co2_ppm=co2,par_canopy_umol=par,
                   density=r.density,growing_area_ratio=.167,day_elapsed=0)
    return plant.x_s+plant.x_ns


def main():
    results=[]
    for i in (1,2):
        key=f'agc3_exp{i}'
        base=LETTUCE/('1st Experiment' if i==1 else '2nd Experiment')
        records={p.parent.name:harvest(p) for p in base.rglob('GreenhouseCrop.xlsx')}
        data=DATA[key][2]()
        ref=records['reference']
        # Match estimated whole-compartment dry biomass using the paired sample ratio.
        lo,hi=.001,.5
        for _ in range(16):
            mid=(lo+hi)/2
            if biomass(data['reference'][0],mid)<ref['fresh']*ref['fraction']:
                lo=mid
            else:
                hi=mid
        for team,(rows,y) in data.items():
            a=records[team]
            assert abs(y-a['fresh'])<.01
            dm=biomass(rows,mid)
            pred=dm/ref['fraction']
            results.append(dict(dataset=key,team=team,**a,k=mid,dm_sim=dm,fw_sim=pred,ape=100*abs(pred/y-1),
                                diagnostic_ape=100*abs(dm/a['fraction']/y-1) if a['fraction'] else None))
    write('lettuce_dry.csv',results)

if __name__=='__main__':
    main()
