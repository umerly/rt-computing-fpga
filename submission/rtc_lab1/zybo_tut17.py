# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 120
$comment Dictionary example with Ip-Cores using RegBlock
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))  
print(ip)     

ip['bridge'].set_u32(0x1,0x12345678)  # write 0x12345678 to register addr 0x1

for i in range(10):
    print('{:08X}'.format(ip['bridge'].get_u32(0x1)))
    time.sleep(0.1)

timestamp = []
for i in range(10):
    timestamp.append(ip['bridge'].get_u32(0x1))
    time.sleep(0.1)

delta = []
for i in range(len(timestamp)-1):
    print(i,timestamp[i])
    delta.append(timestamp[i+1]-timestamp[i])
print(delta)

#=========================================================
#  TODO: 1) analyze the results of the measurements
#        2) determine the max. and min. delta time

# 2) min., max. and average of the deltas (unit: counter ticks)
min_delta = min(delta)
max_delta = max(delta)
avg_delta = sum(delta) / len(delta)
print('\nmin. delta:     ',min_delta)
print('max. delta:     ',max_delta)
print('average delta:  ',avg_delta)

# 1) analysis: spread between max and min = jitter of time.sleep(0.1)
jitter = max_delta - min_delta
print('jitter (max-min):',jitter)
if avg_delta != 0:
    print('jitter in % of average: {:.3f} %'.format(100 * jitter / avg_delta))
else:
    print('all deltas are 0 -> register does not change (e.g. emulator on PC)')

while True:
    time.sleep(1)