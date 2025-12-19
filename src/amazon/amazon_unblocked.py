import os
import sys
import requests
import bs4
from requests.packages.urllib3.exceptions import InsecureRequestWarning

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from unblock_utils import get_proxies_from_env

requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

url = "https://www.amazon.com/Bose-QuietComfort-45-Bluetooth-Canceling-Headphones/dp/B098FKXT8L"


def main(no_proxy: bool = False):
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--no-proxy", action="store_true", help="Run without proxy (local dry-run)")
    args = parser.parse_args()

    custom_headers = {
        "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
        "accept-language": "en-US,en;q=0.9",
    }

    proxies = None
    if not (no_proxy or args.no_proxy):
        try:
            proxies = get_proxies_from_env()
        except RuntimeError as e:
            print(e)
            print("Set UNBLOCK_USER and UNBLOCK_PASS environment variables before running this script, or use --no-proxy.")
            return

    try:
        if proxies is None:
            session = requests.Session()
            session.trust_env = False
            response = session.get(url, verify=False, headers=custom_headers)
        else:
            response = requests.get(url, proxies=proxies, verify=False, headers=custom_headers)
    except requests.exceptions.ProxyError:
        print("Proxy connection failed — check UNBLOCK_USER/UNBLOCK_PASS or use --no-proxy for a local dry-run.")
        return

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
