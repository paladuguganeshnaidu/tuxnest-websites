"""Submit production sitemap URLs to participating IndexNow engines."""
import json, sys, urllib.request, urllib.error, xml.etree.ElementTree as ET
KEYS = {
  "tuxnest": "444e0e0588f0008c97ff411660589f2b",
  "tuxnestdesktop": "6c95f84bb5798a457125284fbc739ca0",
  "tuxnestforvscode": "b91deb2b837908a1a65cddbcd0a79041",
  "tuxnestlinux": "0f62a776d644e9db0c164a2216892051d",
  "tuxnestssh": "8c4a1d7f9b2e5034a1c6d8e9f0b23456"
}
site = sys.argv[1]
key = KEYS[site]
host = site + ".pages.dev"
origin = "https://" + host
headers = {"User-Agent": "TuxNest-IndexNow/1.0"}
with urllib.request.urlopen(urllib.request.Request(origin + "/" + key + ".txt", headers=headers), timeout=30) as r:
    if r.read().decode().strip() != key:
        raise SystemExit("IndexNow key mismatch")
with urllib.request.urlopen(urllib.request.Request(origin + "/sitemap.xml", headers=headers), timeout=30) as r:
    urls = [e.text for e in ET.fromstring(r.read()).findall(".//{*}loc")]
assert urls and all(u.startswith(origin + "/") for u in urls)
payload = json.dumps(dict(host=host,key=key,keyLocation=origin+"/"+key+".txt",urlList=urls)).encode()
request = urllib.request.Request("https://api.indexnow.org/indexnow", data=payload, headers={"Content-Type":"application/json; charset=utf-8"}, method="POST")
try:
    with urllib.request.urlopen(request,timeout=30) as response:
        print(f"IndexNow HTTP {response.status}: {len(urls)} submitted URLs; not proof of indexing")
except urllib.error.HTTPError as exc:
    raise SystemExit(f"IndexNow HTTP {exc.code}: submission not accepted")
