#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <errno.h>
#include <string.h>
#include <sys/types.h>
#include <time.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <signal.h>
#include <setjmp.h>
#include <sys/wait.h>

int fd_user_mem;
unsigned int *mem_zybo_base;
unsigned int *mem_zybo_reg;
unsigned int *mem_zybo_ram;
unsigned int  CORE_BASE = 0x43C00000;
unsigned int  CORE_REG  = 0x43C10000;
unsigned int  CORE_RAM = 0x8AA00000;
//unsigned int  CORE_RAM = 0xFFFC0000;
unsigned int val; 
int main()
{
	unsigned timestamp0,timestamp1;
	
	printf("hello worlds\n");

	printf("Application PID: %d\n",getpid());

   	/***** memory mapping ****/
     	fd_user_mem = open("/dev/mem", O_RDWR|O_SYNC);
    	if (fd_user_mem < 0) {
        	perror("Error at open() /dev/mem");
        	exit(1);
    	}
    	mem_zybo_base = (unsigned int*)mmap(NULL, 1024*4, PROT_READ|PROT_WRITE, MAP_SHARED, fd_user_mem, CORE_BASE);
    	mem_zybo_reg =  (unsigned int*)mmap(NULL, 1024*4, PROT_READ|PROT_WRITE, MAP_SHARED, fd_user_mem, CORE_REG);
    	mem_zybo_ram =  (unsigned int*)mmap(NULL, 1024*4, PROT_READ|PROT_WRITE, MAP_SHARED, fd_user_mem, CORE_RAM);

	if(mem_zybo_base < 0){
		perror("mmap()for ZYBO base failed");
	}
	if(mem_zybo_reg < 0){
		perror("mmap()for ZYBO reg failed");
	}

	if(mem_zybo_base > 0){
		timestamp0 = *(mem_zybo_base + 0x200);	// timestamp from profiler0
		printf("HW ID   = %08X\n",*(mem_zybo_base + 0));
        	unsigned int systime = *(mem_zybo_base + 1);		
		printf("SYSTiME = %d.%d sec\n",systime/1000,systime%1000);	
		timestamp0 = *(mem_zybo_base + 0x200); // timestamp from profiler0
	
		printf("elapsed time = timestamp*10ns = %dns\n",timestamp0*10);
	}
	
	timestamp0 = *(mem_zybo_base + 0x200);	
	timestamp0 = *(mem_zybo_base + 0x200);
	timestamp1 = *(mem_zybo_base + 0x200);
	
	printf("profiler timestamps = %d, %d\n",timestamp0,timestamp1);
	
	unsigned int cnt=0;
	while(1){
		//sleep(0.01);
	        //*(mem_zybo_ram) = 0x12345678;
	        *(mem_zybo_ram+1) = 0x4711;
		val = *(mem_zybo_ram+1);

		cnt++;
		//timestamp0 = *(mem_zybo_base + 0x200);
		if ((cnt % 1000000) == 0)
			printf("%d (%d) ",cnt/1000000,val);
			fflush(stdout);

	}
        
	printf("exit....\n");
}