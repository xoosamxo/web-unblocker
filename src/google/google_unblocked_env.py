import os
import sys
import requests
import bs4
from requests.packages.urllib3.exceptions import InsecureRequestWarning

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from unblock_utils import get_proxies_from_env

requests.packages.urllib3.disable_warnings(InsecureRequestWarning)


def main():
    keyword = "shoes"
    url = f"https://google.com/search?q={keyword}"

    try:
        proxies = get_proxies_from_env()
    except RuntimeError as e:
        print(e)
        print("Set UNBLOCK_USER and UNBLOCK_PASS environment variables before running this script.")
        return

    response = requests.get(url, proxies=proxies, verify=False)

    soup = bs4.BeautifulSoup(response.text, "lxml")
    search_headings = soup.find_all("h3")
    for info in search_headings:
        print(info.getText())


if __name__ == "__main__":
    main()
