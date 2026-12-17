"""Unit and behavioral tests for the calibrated Hoogendoorn IISI climate computer."""

from __future__ import annotations

from greenhouse_digital_twin.control.iisi_climate_computer import (
    HoogendoornIISIComputer,
    IISISetpoints,
)


def test_iisi_dehumidification_venting_opens_when_humid_even_below_vent_temp():
    ctrl = HoogendoornIISIComputer()
    sp = IISISetpoints(vent_lee_temp_c=24.0, hd_setpoint_gm3=5.0)
    # T = 21 C (< 24 C vent setpoint), RH = 95% -> very low HD (~0.9 g/m3 << 5.0)
    act = None
    for _ in range(4):
        act = ctrl.step(
            t_air_c=21.0, rh_pct=95.0, co2_ppm=500.0,
            t_out_c=14.0, wind_m_s=2.0, is_raining=False, global_rad_w_m2=150.0,
            setpoints=sp,
        )
    assert act is not None
    assert act.lee_vent_pct > 40.0


def test_iisi_rain_protection_caps_roof_vents():
    ctrl = HoogendoornIISIComputer()
    sp = IISISetpoints(vent_lee_temp_c=20.0, vent_wind_temp_c=21.0)
    act = ctrl.step(
        t_air_c=27.0, rh_pct=85.0, co2_ppm=450.0,
        t_out_c=15.0, wind_m_s=3.0, is_raining=True, global_rad_w_m2=50.0,
        setpoints=sp,
    )
    assert act.lee_vent_pct <= 5.0
    assert act.wind_vent_pct <= 3.0


def test_iisi_min_pipe_override_turns_pump_on_and_tracks_target():
    ctrl = HoogendoornIISIComputer()
    sp = IISISetpoints(heating_temp_c=18.0, min_pipe_temp_c=38.0)
    act = None
    for _ in range(8):
        act = ctrl.step(
            t_air_c=21.5, rh_pct=70.0, co2_ppm=600.0,
            t_out_c=10.0, wind_m_s=2.0, is_raining=False, global_rad_w_m2=0.0,
            setpoints=sp,
        )
    assert act is not None
    assert act.pump_on is True
    assert 35.0 <= act.pipe_temp_c <= 40.0


def test_iisi_fogging_respects_official_2p5_gm3_deadzone():
    ctrl = HoogendoornIISIComputer()
    # At T=22 C, ah_sat ~= 19.4 g/m3. RH=75% -> HD ~= 4.85 g/m3.
    # With hd_setpoint=3.5, deadzone ends at 6.0 g/m3 -> fogging must stay 0!
    sp = IISISetpoints(hd_setpoint_gm3=3.5)
    act_dead = ctrl.step(
        t_air_c=22.0, rh_pct=75.0, co2_ppm=500.0,
        t_out_c=15.0, wind_m_s=2.0, is_raining=False, global_rad_w_m2=200.0,
        setpoints=sp,
    )
    assert act_dead.fog_rate_kg_m2_s == 0.0

    # At RH=50% -> HD ~= 9.7 g/m3 > 6.0 -> fogging activates!
    act_dry = ctrl.step(
        t_air_c=22.0, rh_pct=50.0, co2_ppm=500.0,
        t_out_c=15.0, wind_m_s=2.0, is_raining=False, global_rad_w_m2=200.0,
        setpoints=sp,
    )
    assert act_dry.fog_rate_kg_m2_s > 0.0
