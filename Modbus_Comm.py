# cd C:\Users\b_all\Documents\PythonProjekte\Modbus_to_CIQ
# python Modbus_Comm.py



from pyModbusTCP.client import ModbusClient
from pyModbusTCP.utils import (decode_ieee, encode_ieee, long_list_to_word,
                               word_list_to_long)
import math                               
# TCP auto connect on first modbus request
c = ModbusClient(host="192.168.240.1", port=502, unit_id=1, auto_open=True)

# Read values:
regs = c.read_holding_registers(136, 2) # Read running state, first para: Adress; second para: Number of words
regs = c.read_holding_registers(40910, 2) # Actual setpoint
#setpoint = pyModbusTCP.utils.decode_ieee(regs[0], double=False)
setpoint_ieee = int(regs[0] * math.pow(2, 16) + regs[1])
setpoint_decimal = decode_ieee(setpoint_ieee, double=False)

if regs:
    print(regs)
    print(setpoint_decimal)
else:
    print("read error")

# Write values
if c.write_multiple_registers(53248, [0, 2]): # Data in double words, here Start/Stop
    print("write ok")
else:
    print("write error")