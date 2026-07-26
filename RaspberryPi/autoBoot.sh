# This program is called by crontab

# Since the program will run several HC-05 modules it is now necessary to 
# match the specific HC-05 module that is being used the the current setup

# The following lines of code find current MAC address for 
# the current hostname to extract the matching MAC address of the HC05 module

###
###
# Step 1: Get the current hostname
currHostname=$(hostname)
# Step 2: Read the CSV file and search for the MAC address
currMacAddress=$(awk -F, -v hostname="$currHostname" '
    NR > 1 && $1 == hostname { print $2 }
' ~/GitHub/Arduino-HC05-RPi/RaspberryPi/machineIndividualDetails.txt)
###
###


# Stablish connection to the matching HC-05 module MAC address
sudo rfcomm bind rfcomm0 $currMacAddress 

#sleep 10
python3 ~/GitHub/Arduino-HC05-RPi/RaspberryPi/serverPump.py
