import requests, urllib3

from hostUSERpass import PASS, RESTCONF_BASE, RESTCONF_HEADERS, TIMEOUT, USER, VERIFY_SSL

if not VERIFY_SSL:
    urllib3.disable_warnings(urllib3.exceptions. InsecureRequestWarning)

url = f"{RESTCONF_BASE}/ietf-interfaces:interfaces/interface=Loopback99"

r = requests.delete(
    url, 
    auth=(USER, PASS), 
    headers=RESTCONF_HEADERS,
    verify=VERIFY_SSL, 
    timeout=TIMEOUT,
)

print("DELETE Status:", r.status_code)
print(r.text)
