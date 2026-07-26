In order to obtain copies from the same RPi one can clone the SD to avoid repeating the setting up of the RPi from scratch

1 // In the donor RPi open Accessories > SD Card Copier
2 // In the section: Copy From Device select the donor RPi, in this case: SN32G (/dev/mmcblk0) Maybe yours is different.
3 // Plug the SD card into the USB port using an adapter, then select the SD card in the Copy Device section. Click start.
4 // Once done, proceed to introduce the new SD card in a new RPi 

5 //To change the username open a terminal and run the following commands to create a password as a root
$ sudo passwd root

6 // Then go to Preferences > Raspberry Pi Configuration > System and desable Auto Login.
7 // Then reboot and access as root with the password you previously created
8 // Once inside the RPi open a new terminal and run the following commands
usermod -l <newUserName> <previousUserName>
usermod -m -d /home/<newUserName> <newUserName>

9 //Log out and log in using the the username. It will have the same password as the previous username
10 // Enable again auto Login
11 // Change the hostname
// Go to Menu > Preferences > Raspberry Pi Configuration > System > ChangeHostname
// Write the new hostname, preferably it will also match the <newUserName
// Reboot

12 // Make sure that sudo commands run without the need for a password
$ sudo ~/Desktop/sudoTest.txt
// If a file is being created with no prompt for introducing the sudo password skip this step
// If a password prompt appears do
$ sudo visudo
// Add a line to disable the password prompt for that specific user
<username> ALL=(ALL) NOPASSWD: ALL
// Save and exit
// Try the precious command again to create a file. If set up properly there should not be a password prompt

==== Check the sanity of Programs ====
1// Check that GitHub Repository is up-to-date and the stderr.txt file prints some information
2// Write to crontab the mounting of the GoogleDrive folder and the autoBoot.sh to start the task automatically
$ crontab -e
// Add the following lines
@reboot bash ~/GitHub/Arduino-HC05-RPi/RaspberryPi/autoBoot.sh > ~/Desktop/stderr.txt 2>&1 &
@reboot sleep 30 && rclone mount <RemoteName>:folderInsideYourSharedFolder/moreSubFoldersInsideYourGoogleDrive --drive-shared-with-me $HOME/<RemoteName>/targetFolder > ~/Desktop/stderr.txt 2>&1 &

3// Mount google drive folder mounting correctly
// If the google drive folder is not mounted properly have a look to the stderr.txt file to check for the outcome error.
// In one of the cases it was not mounted because the folder in which it was supposed to be mounted had data already coming from the previous RPi
