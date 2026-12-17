# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 150
$comment Determine min/max/average times to access pmod pins
"""
import time
from regBlockEMU import RegBlock 

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()

# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

#===================================================
#  TODO: 1) for 1000 write operations to the pmod, determine min, max and average times
#        2) print the results
#
pmod_addr = 0x05   # regs8_rtl.vhd:  pmod_o <= reg05(7 downto 0)

# a read of the profiler register returns the ticks (10ns) since the PREVIOUS read
access_times = []
for cnt in range(1000):
    profiler(0)                        # dummy read from profiler register -> restarts the measurement
    ip['core'].set_u32(pmod_addr,cnt)  # write counter value to PMOD
    deltatime = profiler(0)            # time difference since dummy read
    access_times.append(deltatime)
    time.sleep(0.001)

# convert ticks to usec: 1 tick = 10ns -> 100 ticks = 1 usec
access_us = [t/100 for t in access_times]
min_us = min(access_us)
max_us = max(access_us)
avg_us = sum(access_us) / len(access_us)

print('\nPMOD write access times for {} write operations:'.format(len(access_us)))
print('min. time:     {:10.2f} us'.format(min_us))
print('max. time:     {:10.2f} us'.format(max_us))
print('average time:  {:10.2f} us'.format(avg_us))

print('press CTRL-C to terminate')
while True:
    time.sleep(1)