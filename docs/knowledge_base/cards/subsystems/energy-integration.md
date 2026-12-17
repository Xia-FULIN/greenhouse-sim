# Energy and external simulator integration

Keep device electrical input, delivered heat/light/mass flow and rejected or stored energy explicit. External tools such as EnergyPlus belong behind an adapter and must not silently replace local greenhouse equations.

Greenhouses-Library provides system-scale coupling concepts; GreenLightPlus provides an EnergyPlus integration case. Neither supplies AGC-specific energy parameters.

