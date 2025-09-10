import requests
import time 

url = "https://script.google.com/macros/s/AKfycbzEtm0rrgN4Wx1gweD2osr5/exec?RunStatus=0"

while True:
    try:
        response = requests.get(url, timeout=10)
        print("Status:", response.status_code)
        print("Response:", response.text)
        time.sleep(10)
    except Exception as e:
        print("Error:", e)