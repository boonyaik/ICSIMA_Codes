import requests
import time 
import psutil


while True:
    
    TARGET = "AcquireData.py"
    found = False

    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            # Check if the target script name appears in the command line
            if proc.info['cmdline'] and any(TARGET in part for part in proc.info['cmdline']):
                print(f"{TARGET} is running with PID {proc.info['pid']}")
                found = True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    url = "https://script.google.com/macros/s/AKfycbzEtm0rrgGrPDFEFweD2osr5/exec?RunStatus=" + str(int(found))
    print(url)


    try:
        response = requests.get(url, timeout=10)
        print("Status:", response.status_code)
        print("Response:", response.text)
        time.sleep(10)
    except Exception as e:
        print("Error:", e)