import os
import sys
import requests
import bs4
from requests.packages.urllib3.exceptions import InsecureRequestWarning

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from unblock_utils import get_proxies_from_env

requests.packages.urllib3.disable_warnings(InsecureRequestWarning)


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--no-proxy", action="store_true", help="Run without proxy (local dry-run)")
    args = parser.parse_args()

    keyword = "shoes"
    url = f"https://google.com/search?q={keyword}"

    proxies = None
    if not args.no_proxy:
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
            response = session.get(url, verify=False)
        else:
            response = requests.get(url, proxies=proxies, verify=False)
    except requests.exceptions.ProxyError:
        print("Proxy connection failed — check UNBLOCK_USER/UNBLOCK_PASS or use --no-proxy for a local dry-run.")
        return

    soup = bs4.BeautifulSoup(response.text, "lxml")
    search_headings = soup.find_all("h3")
    for info in search_headings:
        print(info.getText())


if __name__ == "__main__":
    main()
import requests
import bs4
from requests.packages.urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(InsecureRequestWarning)


keyword = "shoes"
url = f"https://google.com/search?q={keyword}"

proxies = {
    "http": "http://USERNAME:PASSWORD@unblock.oxylabs.io:60000",
    "https": "http://USERNAME:PASSWORD@unblock.oxylabs.io:60000",
}


response = requests.get(url, proxies=proxies, verify=False)

soup = bs4.BeautifulSoup(response.text, "lxml")
search_headings = soup.find_all("h3")
for info in search_headings:
    print(info.getText())
