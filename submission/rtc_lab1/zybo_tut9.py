# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 80
$comment  Nested lists demo
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        size = os.path.getsize(file)
        file_list.append([file,size])
    
    for i,file in enumerate(file_list):
        print('{:4d}\t{}\t{} bytes'.format(i,file[0],file[1]))  
    return file_list

result = list_scripts()

sorted_result = sorted(list_scripts(),reverse = True) 
print('\n---------------------------------------')
print(result)
print('\n---------------------------------------')
print(sorted_result)
print('\n---------------------------------------')
    
#====================================================================================
#  TODO: 1) from the result list, create a list which only contains the file sizes, 
#        2) sort this list in ascending order  and print it
#        3) compute and print the sum of all file sizes

# 1) each element of result is [filename, size] -> take index 1
sizes = [item[1] for item in result]
print('File sizes:',sizes)

# 2) sort in ascending order
sorted_sizes = sorted(sizes)
print('Sorted file sizes:',sorted_sizes)

# 3) sum of all file sizes
total_size = sum(sizes)
print('Sum of all file sizes:',total_size,'bytes')

while True:
    time.sleep(1)
    
    