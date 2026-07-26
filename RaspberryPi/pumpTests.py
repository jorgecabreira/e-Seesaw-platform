#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Feb 13 15:09:04 2025

@author: J.Cabrera-Moreno
Postdoctoral Fellow
Evolutionary Cognition Group
Institute of Evolutionary Anthropology
University of Zürich

Description:
    Script for testing porpuses
"""

# import time
# import random
# from gpiozero import OutputDevice, LED

# # Initialize GPIO for pump control
# pinPump = OutputDevice(21)
# pinLED = LED(3)

# # Span for random wating times
# delayMinTime = 5
# delayMaxTime = 12

# # Time the pump is on
# rewardTime = 5


# # Function to blink LED as a signal
# def LEDsignal():
#     for _ in range(15):
#         pinLED.on()
#         time.sleep(0.1)
#         pinLED.off()
#         time.sleep(0.1)
#     pinLED.on()
#     time.sleep(7)
#     pinLED.off()

# try:
#     while True:
#         wait_time = random.randint(delayMinTime, delayMaxTime)  # Random delay between 5 to 12 seconds
#         print(f"Waiting for {wait_time} seconds before turning on the pump.")
#         time.sleep(wait_time)
        
#         # Turn on pump
#         pinPump.on()
#         print("Pump ON")
#         time.sleep(rewardTime)  # Keep pump on for 5 seconds
        
#         # Turn off pump
#         pinPump.off()
#         print("Pump OFF")
        
# except KeyboardInterrupt:
#     print("Program terminated by user")
# finally:
#     pinPump.off()
#     print("Cleanup: Pump turned off")


import time
import random
from gpiozero import OutputDevice, LED

# Initialize GPIO for pump control
pinPump = OutputDevice(21)
pinLED = LED(3)

# Function to blink LED as a signal (unused in current tests but available)
def LEDsignal():
    for _ in range(15):
        pinLED.on()
        time.sleep(0.1)
        pinLED.off()
        time.sleep(0.1)
    pinLED.on()
    time.sleep(7)
    pinLED.off()

def randomPumpTrigger():
    """
    This test randomly triggers the pump.
    User inputs:
      - Minimum delay time (seconds)
      - Maximum delay time (seconds)
      - Pump on time (seconds)
    The pump will turn on after a random delay between the min and max values.
    """
    try:
        delayMinTime = float(input("Enter minimum delay time (in seconds): "))
        delayMaxTime = float(input("Enter maximum delay time (in seconds): "))
        rewardTime = float(input("Enter pump on time (in seconds): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if delayMinTime > delayMaxTime:
        print("Minimum delay time must be less than or equal to maximum delay time.")
        return

    print("\nRunning randomPumpTrigger test: The pump will turn on after a random delay between the specified times.")
    
    try:
        while True:
            wait_time = random.uniform(delayMinTime, delayMaxTime)
            print(f"\nWaiting for {wait_time:.2f} seconds before turning on the pump.")
            time.sleep(wait_time)
            
            pinPump.on()
            print("Pump ON")
            time.sleep(rewardTime)
            pinPump.off()
            print("Pump OFF")
    except KeyboardInterrupt:
        print("\nrandomPumpTrigger test terminated by user.")
    finally:
        pinPump.off()
        print("Cleanup: Pump turned off.")

def PumpTriggerOnCommand():
    """
    This test turns on the pump when the user triggers it via the keyboard.
    At startup, the user specifies how long (in seconds) the pump should run upon trigger.
    Press Enter to trigger the pump, or type 'exit' to quit.
    """
    try:
        pumpDuration = float(input("Enter pump run time (in seconds) upon command: "))
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return

    print("\nRunning PumpTriggerOnCommand test: The pump will run for the specified time when triggered by keyboard command.")
    
    try:
        while True:
            command = input("\nPress Enter to trigger the pump (or type 'exit' to quit): ")
            if command.lower() == 'exit':
                break
            pinPump.on()
            print("Pump ON")
            time.sleep(pumpDuration)
            pinPump.off()
            print("Pump OFF")
    except KeyboardInterrupt:
        print("\nPumpTriggerOnCommand test terminated by user.")
    finally:
        pinPump.off()
        print("Cleanup: Pump turned off.")

def main():
    print("Select test to run:")
    print("1: randomPumpTrigger - Pump turns on after a random delay between specified times.")
    print("2: PumpTriggerOnCommand - Pump runs on command for a specified duration.")

    choice = input("Enter 1 or 2: ").strip()

    if choice == '1':
        randomPumpTrigger()
    elif choice == '2':
        PumpTriggerOnCommand()
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()
