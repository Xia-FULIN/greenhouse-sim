from math import isclose
from tools.agc_rh_components import F, split, summary

def state(t,a):
    return {"T_C":t,"AH_g_m3":a,"RH_pp":F(t,a)}

def test_exact_rh_split_and_order_symmetry():
    p=split(state(24.,15.2),state(25.,16.2))
    assert p["T_component"]<0<p["water_component"]
    assert isclose(p["T_component"]+p["water_component"],p["RH_error"],abs_tol=1e-10)
    q=split(state(25.,16.2),state(24.,15.2))
    assert isclose(q["T_component"],-p["T_component"],abs_tol=1e-10)
    assert isclose(q["water_component"],-p["water_component"],abs_tol=1e-10)

def test_t_and_water_both_improve_but_rh_can_worsen():
    t=24.
    o=state(t,0.7*100/F(t,1))
    # Original warmer error is canceled by its water overestimate.
    old=state(26.,0.7*100/F(26.,1))
    new=state(24.4,o["AH_g_m3"]+1.)
    assert abs(new["T_C"]-o["T_C"])<abs(old["T_C"]-o["T_C"])
    assert abs(new["AH_g_m3"]-o["AH_g_m3"])<abs(old["AH_g_m3"]-o["AH_g_m3"])
    s=summary([split(o,old),split(o,new)])
    assert abs(old["RH_pp"]-o["RH_pp"])<abs(new["RH_pp"]-o["RH_pp"])
    assert s["n_opposite_sign"]==2

