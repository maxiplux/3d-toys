# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# ref: (lib symbol, value, footprint, LCSC, MPN, {pin: net})
FP_T="TerminalBlock_Phoenix:TerminalBlock_Phoenix_PTSM-0,5-2-2.5-H-THR_1x02_P2.50mm_Horizontal"
FP_U="Package_SO:HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm_Mask2.46x2.31mm"
r6="Resistor_SMD:R_0603_1608Metric"; c6="Capacitor_SMD:C_0603_1608Metric"
T=("Connector:Screw_Terminal_01x02",FP_T,"C3818639","Phoenix 1770885")
def t(v,a,b): return (T[0],v,T[1],T[2],T[3],{"1":a,"2":b})
PARTS={
"J1":t("BATTERY 4xAA","BAT_IN","GND"),
"J2":t("SWITCH","SW_OUT","FUSED"),
"J3":t("MOTOR LEFT","ML-","ML+"),
"J4":t("MOTOR RIGHT","MR+","MR-"),
"F1":("Device:Polyfuse","2A hold 16V","Fuse:Fuse_1812_4532Metric","C20812","SMD1812P200TF16",{"1":"BAT_IN","2":"FUSED"}),
"Q1":("Transistor_FET:IRF7404","AO4447A","Package_SO:SOIC-8_3.9x4.9mm_P1.27mm","C125867","AO4447A",{"1":"+6V","2":"+6V","3":"+6V","4":"Q_GATE","5":"SW_OUT","6":"SW_OUT","7":"SW_OUT","8":"SW_OUT"}),
"R3":("Device:R","10k",r6,"C25804","0603WAF1002T5E",{"1":"Q_GATE","2":"GND"}),
"U1":("Driver_Motor:DRV8833PWP","DRV8833PWPR",FP_U,"C50506","DRV8833PWPR",
  {"1":"IO32_WAKE","2":"MR+","3":"SENSE_A","4":"MR-","5":"ML-","6":"SENSE_B","7":"ML+","8":None,"9":"IO25","10":"IO26","11":"VCP","12":"+6V","13":"GND","14":"VINT","15":"IO33","16":"IO27","17":"GND"}),
"R1":("Device:R","0.2","Resistor_SMD:R_1206_3216Metric","C25335","1206W4F200LT5E",{"1":"SENSE_A","2":"GND"}),
"R2":("Device:R","0.2","Resistor_SMD:R_1206_3216Metric","C25335","1206W4F200LT5E",{"1":"SENSE_B","2":"GND"}),
"R4":("Device:R","100k",r6,"C25803","0603WAF1003T5E",{"1":"IO32_WAKE","2":"GND"}),
"C1":("Device:C_Polarized","470uF 16V","Capacitor_SMD:CP_Elec_8x10.5","C88736","16TZV470M8X10.5",{"1":"+6V","2":"GND"}),
"C2":("Device:C","10uF 25V","Capacitor_SMD:C_0805_2012Metric","C15850","CL21A106KAYNNNE",{"1":"+6V","2":"GND"}),
"C3":("Device:C","100nF 50V",c6,"C14663","CC0603KRX7R9BB104",{"1":"+6V","2":"GND"}),
"C4":("Device:C","10nF 50V",c6,"C57112","0603B103K500NT",{"1":"VCP","2":"+6V"}),
"C5":("Device:C","2.2uF 16V",c6,"C23630","CL10A225KO8NNNC",{"1":"VINT","2":"GND"}),
"D1":("Device:LED","GREEN","LED_SMD:LED_0603_1608Metric","C12624","KT-0603G",{"1":"GND","2":"LED_A"}),
"R5":("Device:R","1k",r6,"C21190","0603WAF1001T5E",{"1":"+6V","2":"LED_A"}),
"J5":("Connector_Generic:Conn_01x19","ESP32 right","Connector_PinSocket_2.54mm:PinSocket_1x19_P2.54mm_Vertical","C2932678","KH-2.54FH-1X19P-H8.5",
  {**{str(i):None for i in range(1,20)},"1":"+6V","6":"GND","9":"IO27","10":"IO26","11":"IO25","12":"IO33","13":"IO32_WAKE"}),
"J6":("Connector_Generic:Conn_02x19_Odd_Even","ESP32 left","Connector_PinSocket_2.54mm:PinSocket_2x19_P2.54mm_Vertical","C22373924","HC-PM254-8.5H-2x19PZ",
  {**{str(i):None for i in range(1,39)},"25":"GND","26":"GND","37":"GND","38":"GND"}),
}
