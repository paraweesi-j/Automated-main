# นางสาวปารวี สิทธินาวิน 6630202490 
import csv
import urllib.request
from datetime import datetime

def CalTriangleSpace(W, H):
    return int((W * H) / 2)

SHEET_CSV_URL = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vRPtReZEcml0dKyTl6JEBGrYqCKTz_8g7ox0C-IQN5ufJUTIWaSw6488Nb-fuuMds2V-YfGB5zvLbyY"
    "/pub?output=csv"
)

log_file = "ExecuteLog.txt"

with open(log_file, "w", encoding="utf-8") as log:

    start_time = datetime.now()
    log.write("Start of test at : " + str(start_time) + "\n")

    tester_name = input("Tester Name : ")
    log.write("Tester Name : " + tester_name + "\n\n")

    number_of_test = 0
    number_of_pass = 0
    number_of_fail = 0

    with urllib.request.urlopen(SHEET_CSV_URL) as response:
        lines = response.read().decode("utf-8").splitlines()
        reader = csv.DictReader(lines)

        for row in reader:
            if row["W"] == "" or row["H"] == "" or row["Expected"] == "":
                continue

            test_id = row["TestID"]
            w = float(row["W"])
            h = float(row["H"])
            expected = int(row["Expected"])

            area = CalTriangleSpace(w, h)

            if area == expected:
                log.write(f"{test_id}, {w}, {h}, Pass\n")
                number_of_pass += 1
            else:
                log.write(f"{test_id}, {w}, {h}, Fail\n")
                number_of_fail += 1

            number_of_test += 1

    end_time = datetime.now()

    log.write("\nEnd of test at : " + str(end_time) + "\n")
    log.write("Number of test : " + str(number_of_test) + "\n")
    log.write("Number of pass : " + str(number_of_pass) + "\n")
    log.write("Number of fail : " + str(number_of_fail) + "\n")

print("Testing completed successfully. Check ExecuteLog.txt")
