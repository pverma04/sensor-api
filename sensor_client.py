import requests
import random
import time

#continuously generate random temperature data between 20 and 30 degrees Celsius
#  and send it to the Flask server every 5 seconds
#print server response to console
while True:
    temp = round(random.uniform(20, 30), 2)
    response = requests.post("http://127.0.0.1:5000/readings", json={"temperature": temp})
    print(response.json())
    time.sleep(5)
