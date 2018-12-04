#!/usr/bin/python3

import re
import subprocess

DISP_NAME = 'DSI-1'
MONITOR_SENSOR = '/usr/bin/monitor-sensor'
ORIENTATION0_PATTERN = '=== Has accelerometer \(orientation: (.+)\)'
ORIENTATION1_PATTERN = '\s+Accelerometer orientation changed: (.+)\s*$'
ORI_NORMAL = 'normal'
ORI_RIGHT_UP = 'right-up'
ORI_LEFT_UP = 'left-up'
ORI_BOTTOM_UP = 'bottom-up'
XRANDR_CMD = '/usr/bin/xrandr --output %s --rotate %s'

def rotate(ori):
    if ori == ORI_NORMAL:
        r = 'normal'
    elif ori == ORI_RIGHT_UP:
        r = 'right'
    elif ori == ORI_LEFT_UP:
        r = 'left'
    elif ori == ORI_BOTTOM_UP:
        r = 'inverted'
    subprocess.run((XRANDR_CMD % (DISP_NAME, r)).split())

def main():
    orientation0re = re.compile(ORIENTATION0_PATTERN)
    orientation1re = re.compile(ORIENTATION1_PATTERN)
    p = subprocess.Popen([MONITOR_SENSOR], stdout = subprocess.PIPE)
    for line in iter(p.stdout.readline, b''):
        l = line.rstrip().decode('utf8')
        print(l)
        m = re.match(orientation0re, l)
        if m is not None:
            rotate(m.group(1))
        m = re.match(orientation1re, l)
        if m is not None:
            rotate(m.group(1))


if __name__ == '__main__':
    main()
