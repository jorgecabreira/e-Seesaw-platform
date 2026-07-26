#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jun 15 22:32:23 2024

@author: J.Cabrera-Moreno
Postdoctoral Fellow
Evolutionary Cognition Group
Institute of Evolutionary Anthropology
University of Zürich

Description:
    The following code pairs with an Arduino client via Bluetooth
    using a HC-05 module. The Arduino client monitors the state of
    a button that upon press sends a message via Bluetooth to the
    Raspberry Pi which is read by this code. Then when the message
    arrives this code logs the time and the event (ButtonPressed 
    or RewardDelivered).
"""
