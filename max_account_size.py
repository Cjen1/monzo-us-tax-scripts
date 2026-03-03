#!/usr/bin/env python

import pandas as pd
import math
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-b", type=float, help="Initial Balance")
    parser.add_argument("-f", help="Account from monzo in CSV")
    args = parser.parse_args()

    csv = pd.read_csv(args.f)

    init_balance = float(args.b)

    balance = init_balance
    max_bal = balance
    for _, row in csv.iterrows():
        #print(f"{row['Money Out']},{row['Money In']}:{row['Type']}:{row['Name']}")
        if "pot" in row['Type'].lower():
            continue
        if not math.isnan(row['Money Out']):
            balance += row['Money Out']
        if not math.isnan(row['Money In']):
            balance += row['Money In']

        max_bal = max(balance, max_bal)

    print({"balance": balance, "max_balance": max_bal})
