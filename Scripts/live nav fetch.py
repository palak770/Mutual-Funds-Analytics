import requests
import pandas as pd

# ==============================
# HDFC Top 100 Direct NAV
# ==============================

hdfc_code = 125497

try:
    url = f"https://api.mfapi.in/mf/{hdfc_code}"

    response = requests.get(url, timeout=15)

    print(f"HDFC Status Code: {response.status_code}")

    if response.status_code == 200:

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        nav_df.to_csv(
            "Data/raw/hdfc_top100_nav.csv",
            index=False
        )

        print("HDFC Top 100 NAV saved successfully")

    else:
        print(f"HDFC API returned Status Code {response.status_code}")

except Exception as e:
    print(f"HDFC Error: {e}")


# ==============================
# Fetch NAV for 5 Key Schemes
# ==============================

schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

print("\nFetching NAV data for 5 schemes...\n")

for fund_name, code in schemes.items():

    try:
        url = f"https://api.mfapi.in/mf/{code}"

        response = requests.get(url, timeout=15)

        print(f"{fund_name} -> Status Code: {response.status_code}")

        if response.status_code == 200:

            data = response.json()

            if "data" in data:

                df = pd.DataFrame(data["data"])

                output_file = f"Data/raw/{fund_name}.csv"

                df.to_csv(
                    output_file,
                    index=False
                )

                print(f"Saved Successfully: {output_file}")

            else:
                print(f"No NAV data found for {fund_name}")

        else:
            print(f"API Error {response.status_code} for {fund_name}")

    except Exception as e:
        print(f"Error fetching {fund_name}: {e}")

print("\nNAV Fetch Process Completed")
