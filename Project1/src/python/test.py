import os
import requests
import json
 
url = "http://10.147.37.59:5001/api/esp_data/firm_ver?key=" + os.environ["APP_API_KEY"] + "&code=30BB7BBD4D74"
 
payload = json.dumps({
  "firm_ver": "1.12"
})
headers = {
  'Content-Type': 'application/json'
}
 
response = requests.request("PUT", url, headers=headers, data=payload)
 
print(response.text)