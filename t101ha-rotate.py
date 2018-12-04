#!/usr/bin/python3

import os
import re
import signal
import subprocess
#from time import sleep

DISP_NAME = 'DSI-1'
TOUCH_SCREEN = 'SIS0457:00 0457:11ED'

MONITOR_SENSOR = '/usr/bin/monitor-sensor'
ORIENTATION0_PATTERN = '=== Has accelerometer \(orientation: (.+)\)'
ORIENTATION1_PATTERN = '\s+Accelerometer orientation changed: (.+)\s*$'
ORI_NORMAL = 'normal'
ORI_RIGHT_UP = 'right-up'
ORI_LEFT_UP = 'left-up'
ORI_BOTTOM_UP = 'bottom-up'
XRANDR_CMD = '/usr/bin/xrandr --output %s --rotate %s'
MATRIX_NORMAL = '1 0 0 0 1 0 0 0 1'
MATRIX_RIGHT = '0 1 0 -1 0 1 0 0 1'
MATRIX_LEFT = '0 -1 1 1 0 0 0 0 1'
MATRIX_INVERTED = '-1 0 1 0 -1 1 0 0 1'
XINPUT_CMD = ['/usr/bin/xinput', 'set-prop', None, 'Coordinate Transformation Matrix', None, None, None, None, None, None, None, None, None]
MATRIX_START_INDEX = 4
ENV_DISPLAY = ':0.0'
ENV_XAUTHORITY = '%s/.Xauthority' % os.environ['HOME']

p = None

def rotate(ori):
    if ori == ORI_NORMAL:
        r = 'normal'
        m = MATRIX_NORMAL
    elif ori == ORI_RIGHT_UP:
        r = 'right'
        m = MATRIX_RIGHT
    elif ori == ORI_LEFT_UP:
        r = 'left'
        m = MATRIX_LEFT
    elif ori == ORI_BOTTOM_UP:
        r = 'inverted'
        m = MATRIX_INVERTED
    else:
        print(ori)
        return
    subprocess.run((XRANDR_CMD % (DISP_NAME, r)).split())
    XINPUT_CMD[2] = TOUCH_SCREEN
    matrix = m.split()
    for i in range(len(matrix)):
        XINPUT_CMD[MATRIX_START_INDEX + i] = matrix[i]
    print(XINPUT_CMD)
    subprocess.run(XINPUT_CMD)

def terminate(sig, arg):
    global p
    if p is not None:
        p.terminate()

def main():
    global p
    signal.signal(signal.SIGINT, terminate)
    signal.signal(signal.SIGTERM, terminate)
    os.environ['DISPLAY'] = ENV_DISPLAY
    os.environ['XAUTHORITY'] = ENV_XAUTHORITY
    orientation0re = re.compile(ORIENTATION0_PATTERN)
    orientation1re = re.compile(ORIENTATION1_PATTERN)
    p = subprocess.Popen([MONITOR_SENSOR], stdout = subprocess.PIPE)
    for line in iter(p.stdout.readline, b''):
        l = line.rstrip().decode('utf8')
        m = re.match(orientation0re, l)
        if m is not None:
            rotate(m.group(1))
        m = re.match(orientation1re, l)
        if m is not None:
            rotate(m.group(1))


if __name__ == '__main__':
    main()
