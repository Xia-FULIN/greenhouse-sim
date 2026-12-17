"""Exploratory additive experiment: two independently evaluated mechanisms composed."""
from __future__ import annotations
import argparse,inspect,json,textwrap,math
from pathlib import Path
from types import FunctionType
from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.physics import universal_microclimate as core
from tools import agc_vent_floor_sensitivity as proto
from tools import agc_venlo_active_geometry_candidate as geom
from tools import agc_roof_plenum_candidate as roof
BASE=proto.BASE
NAME="open_geometry_plus_condensate_routing"

def clone():
    code=textwrap.dedent(inspect.getsource(core.UniversalMicroclimateSimulator.run))
    def once(a,b):
        nonlocal code
        if code.count(a)!=1:raise RuntimeError(a)
        code=code.replace(a,b,1)
    a="exchange_inputs(hw, p, r, day_elapsed, se, sb, led, vl, vw)"
    once(a,"exchange_geometry(hw, p, r, day_elapsed, se, sb, led, vl, vw, T)")
    a="""        q_cov, m_cond, t_cov, _t_sky = solve_cover_node(
            T, ah, r.t_out, r.rh_out, r.wind, r.heat_em, se, sb, u_scale_eff
        )"""
    once(a,"""        _groof=0.0005+active_flow(vl,vw,r.wind,T-r.t_out)
        if hw.edition=="agc3_lettuce":
            _b=(1.-.80*se**1.6)*(1.-.82*sb**1.6)
        else:
            _b=(1.-.72*se**3)*(1.-.78*sb**3)
        if abs(0.0005*(1.-_b)+_groof*_b-g_vent)>1e-9:
            raise ArithmeticError("dry exchange must be unchanged by the condensation partition")
        q_cov,m_cond,t_cov,_t_sky,_route=cover_plenum(T,ah,r.t_out,r.rh_out,r.wind,r.heat_em,se,sb,u_scale_eff,_groof,_b)
""")
    a="        rh_sim = _rh_from_ah(T, ah)"
    once(a,a+"""
        ledger=getattr(self,"_research_flow_and_AH",None)
        if ledger is not None:
            ledger.append((g_vent,ah))""")
    ns={**vars(core),"cover_plenum":roof.cover_plenum,"active_flow":geom.active_flow,"exchange_geometry":geom.exchange}
    exec(compile(code,"<compound_geometry_plenum_research>","exec"),ns)
    return type("ResearchCompound", (core.UniversalMicroclimateSimulator,), {"run":ns["run"]})
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--only",choices=("pretrial","agc3_exp2","agc3_exp1","agc4"),action="append")
    arg=ap.parse_args()
    geom.tests();roof.self_test()
    engine=clone()
    def factory(hw,crop,name):
        return proto.factory(hw,crop,BASE) if name==BASE else engine(hw,create_crop_model(crop))
    variants=dict(vars(proto),factory=factory,DYNAMIC_MODES=(BASE,NAME))
    for f in ("one_team","pretrial","agc3","metrics","meta"):
        g=getattr(proto,f);variants[f]=FunctionType(g.__code__,variants,g.__name__,g.__defaults__,g.__closure__)
    doc=dict(protocol="Exploratory composition after separate screening; no new parameter fitted; same warmup and verified endpoint support; not a deployment approval",campaigns={})
    for n in arg.only or ("pretrial","agc3_exp2","agc3_exp1","agc4"):
        if n=="pretrial":
            pts=variants["pretrial"](*proto.grid(proto.ROOT/"challenge documents/ClimateTimeseries.xlsx"))
        elif n=="agc4":
            pts=geom.official(variants,n)
        else:
            pts,_=variants["agc3"](n)
        doc["campaigns"][n]=variants["meta"](pts)
        doc.setdefault("per_origin_24h",{})[n]=[p for p in pts if p["h"]==24]
        print(n,json.dumps(doc["campaigns"][n]["24"]["all"]),flush=True)
        arg.output.write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n",encoding="utf-8")
if __name__=="__main__":
    main()

