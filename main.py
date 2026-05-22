#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, TouchSensor, ColorSensor, InfraredSensor
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch
from pybricks.robotics import DriveBase
from threading import Thread




# Constants.
BASE_SPEED			= 500
TURN_ANGLE			= 60

# Initialize the EV3 brick.
ev3 				= EV3Brick()

# Inicialize the motors.
left_motor			= Motor(Port.B)
right_motor			= Motor(Port.C)

# Initialize sensors.
left_color_sensor	= ColorSensor(Port.S2)
right_color_sensor	= ColorSensor(Port.S4)

# Define colors.
BLACK				= 8
WHITE				= 40
THRESHOLD			= (BLACK + WHITE) / 2

robot = DriveBase(left_motor, right_motor, wheel_diameter=50, axle_track=95)

# Variables.
stop_position	= 0
variable_speed	= 10




def increase_speed():
	global variable_speed
	while True:
		wait(10)
		variable_speed += 5

thread = Thread(target=increase_speed)
thread.start()


def detect_black():
	return left_color_sensor.reflection() < THRESHOLD/2 or right_color_sensor.reflection() < THRESHOLD/2

# Option 1: follow the mapped track. If detects black, goes to option 2.
def option_1():
	# 1ª: reto
	robot.reset()
	while robot.distance() < 1000:
		robot.drive(variable_speed, 0)
		if detect_black():
			return
	# 2ª: direita
	robot.reset()
	while robot.distance() < 360:
		robot.drive(BASE_SPEED, 70)
		if detect_black():
			return
	# 3ª: reto
	robot.reset()
	while robot.distance() < 900:
		robot.drive(BASE_SPEED, 0)
		if detect_black():
			return
	# 4ª: esquerda
	robot.reset()
	while robot.distance() < 350:
		robot.drive(BASE_SPEED, -70)
		if detect_black():
			return
	# 5ª: reto
	robot.reset()
	while robot.distance() < 700:
		robot.drive(BASE_SPEED, 0)
		if detect_black():
			return
	# 5ª: esquerda
	robot.reset()
	while robot.distance() < 350:
		robot.drive(BASE_SPEED, -75)
		if detect_black():
			return
	# 6ª: reto
	robot.reset()
	while robot.distance() < 1000:
		robot.drive(BASE_SPEED, 0)
		if detect_black():
			return
	# 7ª: direita
	robot.reset()
	while robot.distance() < 350:
		robot.drive(BASE_SPEED, 80)
		if detect_black():
			return
	# 8ª: reto
	robot.reset()
	while robot.distance() < 1000:
		robot.drive(BASE_SPEED, 0)
		if detect_black():
			return
	# 9ª: direita
	robot.reset()
	while robot.distance() < 350:
		robot.drive(BASE_SPEED, 70)
		if detect_black():
			return
	# 10ª: pequena reta		
	robot.reset()
	while robot.distance() < 200:
		robot.drive(BASE_SPEED, 0)
		if detect_black():
			return
	# 11ª: leve esquerdo		
	robot.reset()
	while robot.distance() < 350:
		robot.drive(BASE_SPEED, -60)
		if detect_black():
			return
	# 11ª: reto		
	robot.reset()
	while robot.distance() < 1000:
		robot.drive(BASE_SPEED, 0)
		if detect_black():
			return


# Option 2.
def option_2():
	while True:
		robot.drive(BASE_SPEED, 0)
		
		# If left sensor detects black, move back a little and turn right.
		if left_color_sensor.reflection() < THRESHOLD/2:
			stop_position = robot.distance()
			while robot.distance() >= stop_position - 50:
				robot.drive(-BASE_SPEED, 0)
			
			robot.turn(TURN_ANGLE)
		
		# If right sensor detects black, move back a little and turn left.
		elif right_color_sensor.reflection() < THRESHOLD/2:
			stop_position = robot.distance()
			while robot.distance() >= stop_position - 50:
				robot.drive(-BASE_SPEED, 0)
			
			robot.turn(-TURN_ANGLE)
		
		wait(5)
		
if __name__ == "__main__":
	option_1()
	option_2()
