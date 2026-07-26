# eSeesaw
## Description
The eSeesaw is an enhanced version of the existing Seesaw task. In this system, animals 
provide food to their cage mates by jumping on a platform, which uses a seesaw mechanism 
to bring the food closer to other members. The new eSeesaw takes this behavior further by 
integrating a sensor that detects when animals jump onto the platform. This information is 
then sent via Bluetooth to a central module, which controls a peristaltic pump to dispense 
reward.

The eSeesaw system consists of two modules: the TriggerClient and the PumpServer.
- TriggerClient Module:
  - An Arduino Micro is responsible for constantly monitoring the state of a circuit (open/close) using a GPIO pin.
  - When the circuit closes, it sends the state of the pin via an HC-05 Bluetooth module to the Raspberry Pi Zero housed in the PumpServer module.
- PumpServer Module:
  - Upon receiving the signal from the TriggerClient, the Raspberry Pi logs this information to a file.
  - This file is automatically synced to a Google Drive server.
  - Additionally, the pump is triggered to dispense a reward.

## Manual to Setup a new eSeesaw system
All the information needed to setup a new device can be found in the file MAINreadMe.txt

## Run the eSeesaw in the colony
This README provides a step-by-step guide for setting up and operating the eSeesaw system, including the TriggerClient and PumpServer modules. Follow these instructions carefully to ensure proper operation and maintenance.

### Table of Contents

1. [Power on the TriggerClient](#1-power-on-the-triggerclient)
2. [Power on the PumpServer](#2-power-on-the-pumpserver)
3. [Prime the Pump with the Reward](#3-prime-the-pump-with-the-reward)
4. [Test the Bluetooth Connection](#4-test-the-bluetooth-connection)
5. [End of Session](#5-end-of-session)
6. [Turn Off the System](#6-turn-off-the-system)
7. [Store the System](#7-store-the-system)

---

### 1. Power on the TriggerClient

The TriggerClient module must be powered on first to establish a Bluetooth connection.
   - Use a fully charged power bank to power the TriggerClient module via USB.
   - If the power bank's light does not illuminate immediately after connecting the Arduino, press the power button on the power bank once.
   - Observe the LEDs on the TriggerClient module. They should turn on, indicating that the module is successfully powered.

### 2. Power on the PumpServer

Once the TriggerClient is active, proceed to power on the PumpServer module.
   - Connect a fully charged power bank to the Raspberry Pi in the PumpServer via USB.
   - Use the red On/Off switch to trigger the pump.
   - If successful, the pump will run when the switch is set to the On position.

### 3. Prime the Pump with the Reward

Prepare the reward system by filling it with the corresponding reward.
   - Press the red On/Off switch until the reward drips from the other end of the tube.
   - Place the tube ends appropriately, connecting the reward storage to the metal bowl.

### 4. Test the Bluetooth Connection

Ensure the wireless communication between the TriggerClient and PumpServer is functioning correctly.
   - Trigger the Seesaw mechanism by bringing the two screws placed in the seesaw close together.
   - The pump should be triggered immediately afterward.
   - If the pump does not activate, turn off both the TriggerClient and PumpServer.
   - Turn them back on, wait for 2 minutes, and test the Bluetooth connection again.
> [!NOTE]
> Wireless communication may take 1 to 2 minutes to establish after the Raspberry Pi is powered on.

### 5. End of Session

Clean the reward system after the session has ended.
   - Pass hot water through the reward system to clean it. Use the red switch to turn the pump off and on as needed for cleaning.

### 6. Turn Off the System

Safely shut down the system and power banks.
   - Turn off the power banks by pressing their power buttons twice.

### 7. Store the System

Properly store the system components for future use.



> [!CAUTION]
> For disruptions in performance or any problem related to the system, please contact the developer: jorge.cabreramoreno@iea.uzh.ch

