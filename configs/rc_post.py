import requests, urllib3

from hostUSERpass import PASS, RESTCONF_BASE, RESTCONF_HEADERS, TIMEOUT, USER, VERIFY_SSL

if not VERIFY_SSL:
    urllib3.disable_warnings(urllib3.exceptions. InsecureRequestWarning)

url = f"{RESTCONF_BASE}/ietf-interfaces:interfaces"

payload = {
    "ietf-interfaces:interface":{
        "name": "Loopback99",
        "description": "Oka-T, Tomo Okamo, https://www.linkedin.com/in/okamotomo/",
        "type": "iana-if-type:softwareLoopback",
        "enabled": True,
        "ietf-ip:ipv4": {
            "address": [
                {
                    "ip": "9.9.9.1",
                    "netmask": "255.255.255.255",
                }
            ]
        }
    }
}

r= requests.post(
    url,
    auth=(USER, PASS),
    headers=RESTCONF_HEADERS,
    json=payload,
    verify=VERIFY_SSL,
    timeout=TIMEOUT,
)

print("POST Status:", r.status_code)
print(r.text)