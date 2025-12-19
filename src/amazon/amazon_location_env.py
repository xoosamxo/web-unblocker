import os
import sys
import requests
import bs4
from requests.packages.urllib3.exceptions import InsecureRequestWarning

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from unblock_utils import get_proxies_from_env

requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

url = "https://www.amazon.com/Bose-QuietComfort-45-Bluetooth-Canceling-Headphones/dp/B098FKXT8L"


def main():
    custom_headers = {
        "x-oxylabs-geo-location": "11001",
    }

    try:
        proxies = get_proxies_from_env()
    except RuntimeError as e:
        print(e)
        print("Set UNBLOCK_USER and UNBLOCK_PASS environment variables before running this script.")
        return

    response = requests.get(url, proxies=proxies, verify=False, headers=custom_headers)
    if response.status_code != 200:
        print("Error: ", response.status_code)
        print(response.text)
        return
    soup = bs4.BeautifulSoup(response.text, "lxml")
    product_title = soup.find("span", id="productTitle")
    if product_title:
        print(product_title.getText().strip())
    price_element = soup.select_one("div[role='radio'] [class='a-price-whole']")
    if price_element:
        print(price_element.getText().strip())


if __name__ == "__main__":
    main()
