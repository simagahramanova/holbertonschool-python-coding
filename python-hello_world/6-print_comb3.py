#!/usr/bin/python3
for num in range  (0, 10):
    for num1 in range  (num + 1, 10):
        print  ("{:02d}".format(num*10 + num1), end=", "\
         if num < 8 or num1 < 9 else "\n")
