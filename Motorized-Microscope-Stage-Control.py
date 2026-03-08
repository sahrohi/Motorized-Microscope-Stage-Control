import RPi.GPIO as GPIO
import time

# GPIO Pin configuration
X_STEP = 17
X_DIR = 27

Y_STEP = 22
Y_DIR = 23

GPIO.setmode(GPIO.BCM)

GPIO.setup(X_STEP, GPIO.OUT)
GPIO.setup(X_DIR, GPIO.OUT)

GPIO.setup(Y_STEP, GPIO.OUT)
GPIO.setup(Y_DIR, GPIO.OUT)

# Stepper motor movement function
def move_motor(step_pin, dir_pin, steps, direction, delay=0.001):

    GPIO.output(dir_pin, direction)

    for i in range(steps):
        GPIO.output(step_pin, GPIO.HIGH)
        time.sleep(delay)

        GPIO.output(step_pin, GPIO.LOW)
        time.sleep(delay)


try:

    print("Moving X axis forward")
    move_motor(X_STEP, X_DIR, 200, GPIO.HIGH)

    time.sleep(1)

    print("Moving Y axis forward")
    move_motor(Y_STEP, Y_DIR, 200, GPIO.HIGH)

    time.sleep(1)

    print("Moving X axis backward")
    move_motor(X_STEP, X_DIR, 200, GPIO.LOW)

    time.sleep(1)

    print("Moving Y axis backward")
    move_motor(Y_STEP, Y_DIR, 200, GPIO.LOW)

finally:

    GPIO.cleanup()