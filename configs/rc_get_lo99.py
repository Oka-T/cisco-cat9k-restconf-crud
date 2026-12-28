import requests, urllib3

from hostUSERpass import PASS, RESTCONF_BASE, RESTCONF_HEADERS, TIMEOUT, USER, VERIFY_SSL

if not VERIFY_SSL:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

paths = [
    "/ietf-interfaces:interfaces/interface=Loopback99",
    "/Cisco-IOS-XE-native:native/interface/Loopback=99",
]

for path in paths:
    url = f"{RESTCONF_BASE}{path}"
    r = requests.get(
    url,
    auth=(USER, PASS),
    headers=RESTCONF_HEADERS,
    verify=VERIFY_SSL,
    timeout=TIMEOUT,
    )
    print("GET Status:", r.status_code)
    print(r.text)