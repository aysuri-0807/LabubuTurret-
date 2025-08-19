import serial
arduino = serial.Serial(port='COM4',baudrate=9600,timeout=1)

#Contains functions for main

#Remaps pixel values to the display
def remap(value, old_min, old_max, new_min, new_max):
    return (value - old_min) / (old_max - old_min) * (new_max - new_min) + new_min


#Send data to arduino

def send_data(data):
    arduino.write(data.encode()) #Send encoded chunk
    response = arduino.readline().decode().strip()
    return response