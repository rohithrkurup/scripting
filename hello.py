#!/usr/bin/env python3
import sys
import time


name= sys.argv[1]
current_time = time.strftime("%y-%m-%d %h:%m:%s %z")
print(f"hello{name},right now the time is {current_time}") 
