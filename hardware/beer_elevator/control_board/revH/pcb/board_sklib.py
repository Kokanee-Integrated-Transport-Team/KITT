from collections import defaultdict
from skidl import Pin, Part, Alias, SchLib, SKIDL, TEMPLATE

from skidl.pin import pin_types

SKIDL_lib_version = '0.0.1'

board = SchLib(tool=SKIDL).add_parts(*[
        Part(**{ 'name':'Conn_01x02', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Conn_01x02'}), 'ref_prefix':'J', 'fplist':[''], 'footprint':'TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal', 'keywords':'connector', 'description':'Generic connector, single row, 01x02, script generated (kicad-library-utils/schlib/autogen/connector/)', 'datasheet':'', 'pins':[
            Pin(num='1',name='Pin_1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='Pin_2',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'D_Schottky', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'D_Schottky'}), 'ref_prefix':'D', 'fplist':[''], 'footprint':'Diode_SMD:D_SMC', 'keywords':'diode Schottky', 'description':'Schottky diode', 'datasheet':'', 'pins':[
            Pin(num='1',name='K',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='A',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'Fuse', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Fuse'}), 'ref_prefix':'F', 'fplist':[''], 'footprint':'Fuse:Fuse_Littelfuse-NANO2-451_453', 'keywords':'fuse', 'description':'Fuse', 'datasheet':'', 'pins':[
            Pin(num='1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'C_Polarized', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'C_Polarized'}), 'ref_prefix':'C', 'fplist':[''], 'footprint':'Capacitor_THT:CP_Radial_D10.0mm_P5.00mm', 'keywords':'cap capacitor', 'description':'Polarized capacitor', 'datasheet':'', 'pins':[
            Pin(num='1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'LMR51430', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'LMR51430'}), 'ref_prefix':'U', 'fplist':['Package_TO_SOT_SMD:SOT-23-6'], 'footprint':'Package_TO_SOT_SMD:TSOT-23-6', 'keywords':'switching buck converter power-supply voltage regulator', 'description':'4.5-V to 36-V, 3-A synchronous buck converter with 40-ÂµA IQ, SOT-23-6', 'datasheet':'https://www.ti.com/lit/ds/symlink/lmr51430.pdf', 'pins':[
            Pin(num='1',name='GND',func=pin_types.PWRIN,unit=1),
            Pin(num='2',name='SW',func=pin_types.PWROUT,unit=1),
            Pin(num='3',name='VIN',func=pin_types.PWRIN,unit=1),
            Pin(num='4',name='FB',func=pin_types.INPUT,unit=1),
            Pin(num='5',name='EN',func=pin_types.INPUT,unit=1),
            Pin(num='6',name='CB',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'C', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'C'}), 'ref_prefix':'C', 'fplist':[''], 'footprint':'Capacitor_SMD:C_1206_3216Metric', 'keywords':'cap capacitor', 'description':'Unpolarized capacitor', 'datasheet':'', 'pins':[
            Pin(num='1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'L', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'L'}), 'ref_prefix':'L', 'fplist':[''], 'footprint':'Inductor_SMD:L_Bourns_SRP6060FA', 'keywords':'inductor choke coil reactor magnetic', 'description':'Inductor', 'datasheet':'', 'pins':[
            Pin(num='1',name='1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='2',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'R', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'R'}), 'ref_prefix':'R', 'fplist':[''], 'footprint':'Resistor_SMD:R_0603_1608Metric', 'keywords':'R res resistor', 'description':'Resistor', 'datasheet':'', 'pins':[
            Pin(num='1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'SolderJumper_2_Bridged', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'SolderJumper_2_Bridged'}), 'ref_prefix':'JP', 'fplist':[''], 'footprint':'Jumper:SolderJumper-2_P1.3mm_Bridged_RoundedPad1.0x1.5mm', 'keywords':'solder jumper SPST', 'description':'Solder Jumper, 2-pole, closed/bridged', 'datasheet':'', 'pins':[
            Pin(num='1',name='A',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='B',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'Conn_01x09', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Conn_01x09'}), 'ref_prefix':'J', 'fplist':[''], 'footprint':'Connector_PinSocket_2.54mm:PinSocket_1x09_P2.54mm_Vertical', 'keywords':'connector', 'description':'Generic connector, single row, 01x09, script generated (kicad-library-utils/schlib/autogen/connector/)', 'datasheet':'', 'pins':[
            Pin(num='1',name='Pin_1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='Pin_2',func=pin_types.PASSIVE,unit=1),
            Pin(num='3',name='Pin_3',func=pin_types.PASSIVE,unit=1),
            Pin(num='4',name='Pin_4',func=pin_types.PASSIVE,unit=1),
            Pin(num='5',name='Pin_5',func=pin_types.PASSIVE,unit=1),
            Pin(num='6',name='Pin_6',func=pin_types.PASSIVE,unit=1),
            Pin(num='7',name='Pin_7',func=pin_types.PASSIVE,unit=1),
            Pin(num='8',name='Pin_8',func=pin_types.PASSIVE,unit=1),
            Pin(num='9',name='Pin_9',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'TMC2209_BTT_V1.3', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'TMC2209_BTT_V1.3'}), 'ref_prefix':'U', 'fplist':None, 'footprint':'Module:Pololu_Breakout-16_15.2x20.3mm', 'keywords':None, 'description':'', 'datasheet':None, 'pins':[
            Pin(num='1',name='GND',func=pin_types.PASSIVE),
            Pin(num='2',name='VIO',func=pin_types.PASSIVE),
            Pin(num='3',name='B2',func=pin_types.PASSIVE),
            Pin(num='4',name='B1',func=pin_types.PASSIVE),
            Pin(num='5',name='A1',func=pin_types.PASSIVE),
            Pin(num='6',name='A2',func=pin_types.PASSIVE),
            Pin(num='7',name='GND2',func=pin_types.PASSIVE),
            Pin(num='8',name='VM',func=pin_types.PASSIVE),
            Pin(num='9',name='EN',func=pin_types.PASSIVE),
            Pin(num='10',name='MS1',func=pin_types.PASSIVE),
            Pin(num='11',name='MS2',func=pin_types.PASSIVE),
            Pin(num='12',name='PDN_UART',func=pin_types.PASSIVE),
            Pin(num='13',name='PDN_1K',func=pin_types.PASSIVE),
            Pin(num='14',name='CLK',func=pin_types.PASSIVE),
            Pin(num='15',name='STEP',func=pin_types.PASSIVE),
            Pin(num='16',name='DIR',func=pin_types.PASSIVE)] }),
        Part(**{ 'name':'Conn_01x04', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Conn_01x04'}), 'ref_prefix':'J', 'fplist':[''], 'footprint':'Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical', 'keywords':'connector', 'description':'Generic connector, single row, 01x04, script generated (kicad-library-utils/schlib/autogen/connector/)', 'datasheet':'', 'pins':[
            Pin(num='1',name='Pin_1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='Pin_2',func=pin_types.PASSIVE,unit=1),
            Pin(num='3',name='Pin_3',func=pin_types.PASSIVE,unit=1),
            Pin(num='4',name='Pin_4',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'SolderJumper_3_Open', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'SolderJumper_3_Open'}), 'ref_prefix':'JP', 'fplist':[''], 'footprint':'Jumper:SolderJumper-3_P1.3mm_Open_RoundedPad1.0x1.5mm', 'keywords':'Solder Jumper SPDT', 'description':'Solder Jumper, 3-pole, open', 'datasheet':'', 'pins':[
            Pin(num='1',name='A',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='C',func=pin_types.PASSIVE,unit=1),
            Pin(num='3',name='B',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'Conn_01x03', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Conn_01x03'}), 'ref_prefix':'J', 'fplist':[''], 'footprint':'Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical', 'keywords':'connector', 'description':'Generic connector, single row, 01x03, script generated (kicad-library-utils/schlib/autogen/connector/)', 'datasheet':'', 'pins':[
            Pin(num='1',name='Pin_1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='Pin_2',func=pin_types.PASSIVE,unit=1),
            Pin(num='3',name='Pin_3',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'74AHCT125', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'74AHCT125'}), 'ref_prefix':'U', 'fplist':None, 'footprint':'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm', 'keywords':None, 'description':'', 'datasheet':None, 'pins':[
            Pin(num='1',name='1OE',func=pin_types.PASSIVE),
            Pin(num='2',name='1A',func=pin_types.PASSIVE),
            Pin(num='3',name='1Y',func=pin_types.PASSIVE),
            Pin(num='4',name='2OE',func=pin_types.PASSIVE),
            Pin(num='5',name='2A',func=pin_types.PASSIVE),
            Pin(num='6',name='2Y',func=pin_types.PASSIVE),
            Pin(num='7',name='GND',func=pin_types.PASSIVE),
            Pin(num='8',name='3Y',func=pin_types.PASSIVE),
            Pin(num='9',name='3A',func=pin_types.PASSIVE),
            Pin(num='10',name='3OE',func=pin_types.PASSIVE),
            Pin(num='11',name='4Y',func=pin_types.PASSIVE),
            Pin(num='12',name='4A',func=pin_types.PASSIVE),
            Pin(num='13',name='4OE',func=pin_types.PASSIVE),
            Pin(num='14',name='VCC',func=pin_types.PASSIVE)] }),
        Part(**{ 'name':'ISO7742', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'ISO7742'}), 'ref_prefix':'U', 'fplist':None, 'footprint':'Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm', 'keywords':None, 'description':'', 'datasheet':None, 'pins':[
            Pin(num='1',name='VCC1',func=pin_types.PASSIVE),
            Pin(num='2',name='GND1',func=pin_types.PASSIVE),
            Pin(num='3',name='INA',func=pin_types.PASSIVE),
            Pin(num='4',name='INB',func=pin_types.PASSIVE),
            Pin(num='5',name='OUTC',func=pin_types.PASSIVE),
            Pin(num='6',name='OUTD',func=pin_types.PASSIVE),
            Pin(num='7',name='EN1',func=pin_types.PASSIVE),
            Pin(num='8',name='GND1B',func=pin_types.PASSIVE),
            Pin(num='9',name='GND2B',func=pin_types.PASSIVE),
            Pin(num='10',name='EN2',func=pin_types.PASSIVE),
            Pin(num='11',name='IND',func=pin_types.PASSIVE),
            Pin(num='12',name='INC',func=pin_types.PASSIVE),
            Pin(num='13',name='OUTB',func=pin_types.PASSIVE),
            Pin(num='14',name='OUTA',func=pin_types.PASSIVE),
            Pin(num='15',name='GND2',func=pin_types.PASSIVE),
            Pin(num='16',name='VCC2',func=pin_types.PASSIVE)] }),
        Part(**{ 'name':'MountingHole', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'MountingHole'}), 'ref_prefix':'H', 'fplist':[''], 'footprint':'MountingHole:MountingHole_3.2mm_M3', 'keywords':'mounting hole', 'description':'Mounting Hole without connection', 'datasheet':'' })])