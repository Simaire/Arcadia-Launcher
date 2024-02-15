import serial, re, os, time, json
os.chdir(os.path.dirname(os.path.realpath(__file__)))



port_serie = serial.Serial(port = "COM1", baudrate = 9600)
while True:
    data = {
        'badge' : port_serie.readline().decode("utf-8").strip(" \r\n"),
        'time' : time.time()
    }
    print(data)
    time.sleep(3)
    with open('data.json', "w+") as file:
        file.write(json.dumps(data))
    
port_serie.close() 