import requests
import certifi

url = "https://data.moenv.gov.tw/api/v2/cfp_p_02"

response = requests.get(
    url,
    verify=certifi.where(),
    timeout=20
)

print(response.status_code)
print(response.text[:500])