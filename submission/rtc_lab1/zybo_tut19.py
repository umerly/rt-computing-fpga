# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 140
$comment Determine runtime jitter of for-loop with profiler register
"""
import time
from regBlockEMU import RegBlock  

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

# get profiler register value, timetick in multiples of clk cycles = 10ns
timestamp = []
for i in range(10):
    timestamp.append(profiler(0))
    time.sleep(0.1)
print(timestamp)

#===================================================
#  TODO: 1) Determine the runtime jitter of the for-loop
#
#

# each profiler read returns the ticks since the PREVIOUS read -> every value already is a loop time
# the first value is excluded: it measures the time since some earlier read, not a loop iteration
# convert to usec: 1 tick = 10ns -> 100 ticks = 1 usec
delta_us = [t/100 for t in timestamp[1:]]

nominal_us = 100000     # time.sleep(0.1) -> 100 ms nominal loop time
print('\nLoop times of the for-loop iterations:')
for i,d in enumerate(delta_us):
    print('{:4d}\t{:12.2f} us\t deviation from 100 ms: {:+10.2f} us'.format(i,d,d-nominal_us))

min_us = min(delta_us)
max_us = max(delta_us)
avg_us = sum(delta_us) / len(delta_us)
jitter_us = max_us - min_us     # peak-to-peak jitter
print('min. loop time:     {:12.2f} us'.format(min_us))
print('max. loop time:     {:12.2f} us'.format(max_us))
print('average loop time:  {:12.2f} us'.format(avg_us))
print('runtime jitter (max-min): {:.2f} us'.format(jitter_us))
print('average overhead vs. 100 ms: {:+.2f} us'.format(avg_us - nominal_us))
cnt = 0
while True:
    ip['core'].set_u32(0x5,cnt)
    cnt += 1

    time.sleep(0.001)