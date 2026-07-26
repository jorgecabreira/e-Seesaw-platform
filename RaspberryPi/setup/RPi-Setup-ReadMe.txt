==== ACCESS THE RASPBERRY PI ===

1// Try to access the rpi (that is powered via usb-a -- micro-usb connected to a laptop/powerbank use the pwr micro-usb slot on the raspberry PI) via ssh using the following command in your terminal 

$ ssh (Raspberry Pi Name e.g. piz-ecg)@(IP address) # Remove the () when introducing the values

----- The following instructions for machines setup at the University of Zurich Irchel (UZH) -----
If it is impossible to access it might be that the rpi that you are currently setting up does not has yet access to the IoT-UZH internet.
1.1 To solve this connect the RPI to your screen and to a mouse and keyboard.
1.2 Once in the Desktop go to the internet icon (two red crosses in the banner) and try to connect to the uzh-IoT network. It will ask you for a password.
This password can be found under  /G_IEA_PRS$/PS/2_ERC/AutomatedChallenges/readMe.txt
The number of the RPI is written in roman number in the bag that contains the rpi
Once access to the internet is granted turn off the machine and try again the previous step.
* Missing Raspberry Pi 
In case your new Raspberry Pi is not in the file. That means that they have not been setup by the IT team. For that you need to contact
the current IT at the institute and ask them to provide a fix IP under the network uzh_iot. You need to provide them with the MAC address
of the machine intended to be setup.
Get into the Raspberry Pi (after connecting it to screen, to keyboard and mouse and powering it via usb-a microusb connected to the pwr slot). Then turn on wifi on the Raspberry Pi by pressing on the internet icon (two red crosses in the banner). Then open the terminal (in the banner top left the third icon) and type 
$ ifconfig
Tha should display the MAC for the Ethernet (cabled internet) and the WLAN (wireless internet). Look for the paragraph that starts with
wlan0: flags=...
within this paragraph of data look for the line
ether 2c:cf:67:56:45:c9 txqueuelen 1000 (Ethernet)
this is the MAC address for my current Raspberry Pi 2c:cf:67:56:45:c9 yours is different. 
Send this to the IT team. Each computer has its own MAC address.
----- End of instructions for machines at the University of Zurich Irchel (UZH) -----

----- Instructions for machines setup at the Deutsches Primatenzentrum (DPZ) -----
----- End of instructions for machines at the Deutsches Primatenzentrum (DPZ) -----

2// If it is the first time connecting this specific rpi you will be asked whether you want to access a remote machine. Type yes

3// The password (for the UZH) for all raspberry machines can be found under: /G_IEA_PRS$/PS/2_ERC/AutomatedChallenges/readMe.txt

4// Once inside you should be seeing a green coloured text (the name of the machine). Continue with the following steps

====SETPUP BLUETOOTH CONNECTION====
!!!JUMP DIRECTLY TO STEP 3, and just come back if error !!!!!!!!
1// Enable Bluetooth service
$ sudo systemctl enable --now bluetooth

2// In both RPi5 and RPiz2 with Bookworm / Bullseye I got the following error
perl: warning: Please check that your locale settings:
	LANGUAGE = (unset),
	LC_ALL = (unset),
	LC_CTYPE = "UTF-8",
	LANG = "en_GB.UTF-8"
    are supported and installed on your system.
perl: warning: Falling back to a fallback locale ("en_GB.UTF-8").
// I solved it by adding manually the language and the LC_ALL as follows:
// Edit the following file: 
$ sudo nano /etc/default/locale 
// by adding:
LANG=en_GB.UTF-8
LC_CTYPE=en_GB.UTF-8
LC_MESSAGES=en_GB.UTF-8
LC_ALL=en_GB.UTF-8

// EXTRA ERROR//
// If it keeps printing the previous error I run the following lines in the terminal and usually solves the problem
$ export LANGUAGE=en_GB.UTF-8
$ export LANG=en_GB.UTF-8
$ export LC_ALL=en_GB.UTF-8
$ sudo locale-gen en_GB.UTF-8

//EXTRA ERROR//
// Another error appeared
Failed to start bluetooth.service: Unit bluetooth.service has a bad unit file setting.
See system logs and 'systemctl status bluetooth.service' for details.
// I found out that I forgot to add the Post in ExecStartPost section 3

3// Enable Bluetooth service
$ sudo systemctl enable --now bluetooth

4// Edit the next file to load rfcomm automatically
$ sudo nano /etc/modules-load.d/modules.conf
// Add the following line
rfcomm

5// Reboot the system and access again through ssh (see section 1)
$ sudo reboot

6// Pairing with the HC-05 Module
// Turn on the already setup Arduino

7// Access the bluetooth console in the RPi
$ sudo bluetoothctl 

8// Pair with bluetooth module
8.1// type: agent on
[bluetooth]# agent on
8.2// type: scan on
[bluetooth]# scan on
  Discovery started
  [CHG] Device 98:D3:31:50:4A:C1 Name: HC-05
  [CHG] Device 98:D3:31:50:4A:C1 Alias: HC-05
8.3// type: pair (the MAC of your HC-05 Module). You can identify it by searching for the name you gave it
[bluetooth]# pair 98:D3:31:50:4A:C1
  Attempting to pair with 98:D3:31:50:4A:C1
  [CHG] Device 98:D3:31:50:4A:C1 Connected: yes
  Request PIN code
8.4// type: 1234
  [agent] Enter PIN code: 1234
  [CHG] Device 98:D3:31:50:4A:C1 UUIDs: 00001101-0000-1000-8000-00805f9b34fb
  [CHG] Device 98:D3:31:50:4A:C1 ServicesResolved: yes
  [CHG] Device 98:D3:31:50:4A:C1 Paired: yes
  Pairing successful
  [CHG] Device 98:D3:31:50:4A:C1 ServicesResolved: no
  [CHG] Device 98:D3:31:50:4A:C1 Connected: no
8.5// type: trust (MAC of HC-05 Module)
[bluetooth]# trust 98:D3:31:50:4A:C1
  [CHG] Device 98:D3:31:50:4A:C1 Trusted: yes
  Changing 98:D3:31:50:4A:C1 trust succeeded
8.6// type exit
[bluetooth]# exit

9// Create a serial device
$ sudo rfcomm bind rfcomm0 (HC-05's MAC)

10// Update the /RaspberryPi/machineIndividualDetails.txt file by adding the name and the MAC address of the HC-05.

====GET REPOSITORY TO LOCAL FOLDER====
1// Create a folder in the Raspberry Pi where all the code will be stored
$ mkdir /home/(piName)/GitHub # Remove the () when replacing the name of the Raspi

2// Move all the directory from your local computer (or download it from GitHub) to then move it through SSH to the Raspberry using the following command
Open a terminal in your local computer (MAC, if Windows look for something similar)
scp -rp /Users/(UserName)/Documents/GitHub/Arduino-HC05-RPi (piName)@IPAddress:/home/(piName)/GitHub # Remove () when replacing the fields with your matching settings

3// Corroborate that the files were moved successfuly by listing the files in the terminal
$ ls /home/(piName)/GitHub/ # Remove () when replacing the name of your Raspi

4// You should see the new folder called Arduino-HC05_RPi in there. if you wanna access deeper folder keep using the command "ls" and the path you want to access

Jump to Get Time...!! ===== Setup a Power On/OFF LED ====
As for the LED the following video contained the clue for me: https://www.youtube.com/watch?v=B2SN_BF4MRQ. It works by using GPIO 14 UART TX (physical pin 8) and an available ground pin (See connection on electronic squematics). Sometimes the UART is disabled by default so one has to add another line of code in /boot/config.txt to enable it. I would recommend you first test the connection before you write anything into the /boot/config.txt or /boot/firmware/config.txt

enable_uart=1


Just for UZH machines!!! ===== Get Time from UZH using IoT network =====
Modern Raspies use systemd's timesync service now; what you do is
1// edit /etc/systemd/timesyncd.conf so that it minmally reads
$ sudo nano /etc/systemd/timesyncd.conf
(...)
[Time]
NTP=time.uzh.ch
FallbackNTP=iea-web01.aim.uzh.ch
(...)

2// then either restart the PI or run "sudo systemctl restart systemd-timesyncd"
Check that it does its thing via "systemctl status systemd-timesyncd"

3// Check the date to corroborate the date and time
$ date

Just for UZH machines!!! ===== Mount the Server for DATA =====
1// create the following folder
$ sudo mkdir /etc/samba

2// create a file:
$ sudo nano /etc/samba/jcabre.creds 
with the following content:
  username=jcabre
  password=<your AD password>
  domain=UZH

3// and set the file permissions to 0600 (readable only by root)
$ sudo chown root:root /etc/samba/jcabre.creds 
$ sudo chmod 0600 /etc/samba/jcabre.creds

4// Then, create a suitable directory in /mnt or elsewhere on the file system to mount your folders into, eg 
$ mkdir /home/piName/Documents/Data

5// finally create an entry (write at the bottom of the file if there is already content in the file): 
$ sudo nano /etc/fstab 
that reads:
//idnas32.d.uzh.ch/G_IEA_PRS$/PS/2_ERC/AutomatedChallenges/eSeesaw/piName /home/piName/Documents/Data cifs credentials=/etc/samba/jcabre.creds,rw,uid=piName,_netdev,x-systemd.requires=network-online.target,x-systemd.automount 0 0

6// Then, create a folder under '/G_IEA_PRS$/PS/2_ERC/AutomatedChallenges/eSeesaw/piName' using your main pc

7// Return to the Pi and run in the terminal:
$ sudo mount -a 
and you're done.

8// To test whether the mounting worked create a file in your computer and pasted in the newly folder created for this Pi and check whether it exits in your Pi by using the comand "ls"
$ ls /home/piName/Documents/Data/
The file you created in you main computer must appear here

===== Setup CronJobs ====
1// Create a cronjob that will start the task as soon as the Pi turns on
$ crontab -e

2// if accessing for the first time choose nano as editor select nano as editor by typing the corresponding index in the list provided. In this case the inde is 1, so you would type 1
1. /bin/nano         <------- easiest
2. /usr/bin/vim.tiny
3. bin/ed

3// add the following lines to the end of the file
@reboot sleep 30 && bash ~/GitHub/Arduino-HC05-RPi/RaspberryPi/autoBoot.sh > ~/Desktop/stderr.log 2>&1

4// When you dont want the program to run every time you boot the raspberry pi comment this line by adding a # at the vey beggining:
#@reboot sleep 30 && bash ~/GitHub/Arduino-HC05-RPi/RaspberryPi/autoBoot.sh > ~/Desktop/stderr.log 2>&1

5// Reboot the Pi and then shutdown. Everything has been setup!
Contrats :)
