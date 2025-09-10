import requests
import time 
import psutil
import os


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

 

    file_path = "iss_location.csv"  # path to local file
    size_bytes = os.path.getsize(file_path)
    print(f"Size: {size_bytes} bytes ({size_bytes/1024:.2f} KB / {size_bytes/(1024*1024):.2f} MB)")


    url = f"https://script.google.com/macros/s/AKfycbzEDFEFweD2osr5/exec?RunStatus={int(found)}&Filesize={size_bytes}"
    print(url)


    try:
        response = requests.get(url, timeout=10)
        print("Status:", response.status_code)
        print("Response:", response.text)
        time.sleep(10)
    except Exception as e:
        print("Error:", e)