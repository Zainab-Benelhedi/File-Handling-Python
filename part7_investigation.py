#I used Python’s csv.reader instead of manually splitting lines because some fields
# (like "DEPUTY CHIEF OF DEPARTMENT,(FIRE DEPARTMENT)")
# contain commas inside quoted text, which breaks simple string splitting
import csv
import os

try:
    if not os.path.exists("data/merged_data.csv"):
        print("merged_data.csv not found.")
        exit()

    keyword = input("Enter a job title keyword: ").strip().lower()

    matches = []
    total_basepay = 0
    highest_totalpay = 0

    with open("data/merged_data.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)

        job_index = header.index("JobTitle")
        basepay_index = header.index("BasePay")
        totalpay_index = header.index("TotalPay")

        for row in reader:
            job_title = row[job_index].lower()

            if keyword in job_title:
                matches.append(row)

                basepay = float(row[basepay_index])
                totalpay = float(row[totalpay_index])

                total_basepay += basepay

                if totalpay > highest_totalpay:
                    highest_totalpay = totalpay

    count = len(matches)

    if count == 0:
        print("No matching job titles found.")
    else:
        avg_basepay = total_basepay / count

        print("Number of matches:", count)
        print("Average BasePay:", round(avg_basepay, 2))
        print("Highest TotalPay:", round(highest_totalpay, 2))

        with open("data/custom_search.csv", "w", newline="", encoding="utf-8") as out:
            writer = csv.writer(out)
            writer.writerow(header)
            writer.writerows(matches)

        print("Results saved to custom_search.csv")

except FileNotFoundError:
    print("File not found error.")

except ValueError:
    print("Data conversion error.")

except Exception as e:
    print("Unexpected error:", e)
