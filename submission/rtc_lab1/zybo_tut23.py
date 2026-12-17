# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 180
$comment  matplotlib demo - display image - X11 output on ZYBO
"""

import os
import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib import image
from matplotlib import pyplot as plt 

# load image as pixel array
image = image.imread('python_logo.png')
# summarize shape of the pixel array
print(image.dtype)
print(image.shape)
# display the array of pixels as an image

plt.imshow(image)
plt.show()

#=======================================================================
#
#  TODO:  add a function to plot the image, when a ZYBO button is pressed
#
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
buttons_addr  = 0x0   # same register as the sliders: buttons = bits 3..0, sliders = bits 7..4

ip = dict()
# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

def get_buttons():
    value = ip['core'].get_u32(buttons_addr)
    value &= 0xF        # buttons are the lowest 4 bits -> no shift needed
    return value

def plot_image(img, title):
    plt.imshow(img)
    plt.title(title)
    plt.show()          # blocks until the image window is closed

print('press a ZYBO button to plot the image, CTRL-C to terminate')
old_buttons = get_buttons()
while True:
    buttons = get_buttons()
    if buttons != 0 and old_buttons == 0:      # react only when a button is newly pressed
        print('button pressed: {:04b} -> plotting image'.format(buttons))
        plot_image(image, 'button state {:04b}'.format(buttons))
        buttons = get_buttons()                # state after the window was closed
    old_buttons = buttons
    time.sleep(0.05)