# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 153
$comment Access the buzzer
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
#  TODO: 1) print out the buzzer frequency
#        
#
buzzer_addr = 0x09 # ????? get pmod_o address from register table
cnt = 0
buzzer_state = 0
buzzer_select = 1

#--- play the birthday tune on the buzzer --------------------------------------
# the buzzer pin is toggled with half the period of the note frequency:
# 1 period = 2 toggles -> half_period = 1 / (2 * frequency)
NOTES = {'G4': 392.00, 'A4': 440.00, 'B4': 493.88, 'C5': 523.25,
         'D5': 587.33, 'E5': 659.25, 'F5': 698.46, 'G5': 783.99}

# (note, length in beats)
BIRTHDAY_TUNE = [('G4',0.75),('G4',0.25),('A4',1),('G4',1),('C5',1),('B4',2),
                 ('G4',0.75),('G4',0.25),('A4',1),('G4',1),('D5',1),('C5',2),
                 ('G4',0.75),('G4',0.25),('G5',1),('E5',1),('C5',1),('B4',1),('A4',2),
                 ('F5',0.75),('F5',0.25),('E5',1),('C5',1),('D5',1),('C5',2)]
BEAT = 0.4          # seconds per beat
GAP  = 0.03         # short silence between notes, so repeated notes are audible

def play_tone(freq, duration):
    half_period = 1 / (2 * freq)
    state = 0
    t_end  = time.perf_counter() + duration
    t_next = time.perf_counter()
    while t_next < t_end:
        state = 1 - state
        ip['core'].set_u32(buzzer_addr,(state << 4) + buzzer_select)
        t_next += half_period
        while time.perf_counter() < t_next:   # busy wait: much more precise than time.sleep()
            pass
    ip['core'].set_u32(buzzer_addr,buzzer_select)   # buzzer off

print('Playing birthday tune...')
for note, beats in BIRTHDAY_TUNE:
    play_tone(NOTES[note], beats * BEAT - GAP)
    time.sleep(GAP)
#-------------------------------------------------------------------------------

sum_ms = 0.0       # sum of loop times since the last printout
profiler(0)                        # dummy read from profiler register
while True:
    buzzer_state = 1-buzzer_state
    buzzer_reg = (buzzer_state << 4) + buzzer_select
    ip['core'].set_u32(buzzer_addr,buzzer_reg)  # write value to buzzer register
    deltatime = profiler(0)  / 100000          # time difference for loop iteration
    sum_ms += deltatime
    if (cnt % 1000) == 0:
        print('Loop iteration time = {:.3f} ms'.format(deltatime))
        # buzzer toggles once per loop iteration -> 1 period = 2 iterations
        # frequency = 1 / (2 * average loop time of the last 1000 iterations)
        if cnt > 0 and sum_ms > 0:
            print('Buzzer frequency    = {:.1f} Hz'.format(1000 / (2 * sum_ms / 1000)))
        sum_ms = 0.0
    cnt += 1
    sleeptime = 0.001
    time.sleep(sleeptime)