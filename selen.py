#!/usr/bin/env python3

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import re

chrome_op = Options()
chrome_op.binary_location = "/home/flash/Downloads/chrome-linux64/chrome"

extensionPath = "/home/flash/Desktop/exten/dist"

chrome_op.add_argument(f"--load-extension={extensionPath}")
chrome_op.add_argument("--disable-features=DisableLoadExtensionCommandLineSwitch")

chrome_op.add_experimental_option("detach", True)

chrome_op.set_capability("goog:loggingPrefs", {"browser": "ALL"})


driver = webdriver.Chrome(options=chrome_op)
driver.get("chrome-extension://mbempaeekjeonopdlfecmmblgdbgjead/options.html")

driver.implicitly_wait(2)


# Put the file

text = driver.find_element(by=By.ID, value="file")
text.send_keys("/home/flash/Downloads/residency.eml")


def runCode(addOrDelTypeCookie: int, addOrDelValCookie: int, num: int):
    """Test."""
    time_vals = []
    for i in range(num):
        print("Inside here")
        driver.implicitly_wait(2)
        time.sleep(15)

        driver.get("http://localhost:3000/")
        if addOrDelTypeCookie == 1:
            driver.add_cookie({"name": "format", "value": "at"})
            # addOrDelTypeCookie = 0
        elif addOrDelTypeCookie == -1:
            driver.delete_cookie("format")
            addOrDelTypeCookie = 0

        if addOrDelValCookie == 1:
            driver.add_cookie({"name": "type", "value": "at"})
            # addOrDelValCookie = 0
        elif addOrDelValCookie == -1:
            driver.delete_cookie("type")
            addOrDelValCookie = 0

        driver.implicitly_wait(30)
        time.sleep(30)

        browserLogs = driver.get_log("browser")

        driver.implicitly_wait(30)

        for i in browserLogs:
            if "to run" in i["message"]:
                timer = re.findall(r"\d*\.*\d+", i["message"])
                # print(f"It took {timer[-1]} time to run on {i['message']}")
                time_vals.append(float(timer[-1]))
        time.sleep(15)
    del time_vals[0]
    print(f"Total time is {time_vals} and average is {sum(time_vals) / len(time_vals)}")


runCode(0, 0, 10)
runCode(0, 1, 10)
runCode(1, -1, 10)
runCode(1, 1, 10)

driver.quit()
