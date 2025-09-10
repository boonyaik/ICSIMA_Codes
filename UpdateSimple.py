import requests

url = "https://script.google.com/macros/s/AKfycbzEtm0rrPDFEFweD2osr5/exec?RunStatus=12"

try:
    response = requests.get(url, timeout=10)
    print("Status:", response.status_code)
    print("Response:", response.text)
except Exception as e:
    print("Error:", e)