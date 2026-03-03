#!/usr/bin/env python

import pandas as pd
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", help="Account from monzo in CSV")
    parser.add_argument("--use-description", action="store_true",
                        help="Match 'interest' in Description field instead of timestamp heuristic")
    args = parser.parse_args()

    csv = pd.read_csv(args.f)

    def is_interest_by_description(row):
        return (not pd.isna(row['Description'])
                and 'interest' in row['Description'].lower())

    def is_interest_by_timestamp(row):
        date = pd.to_datetime(row['Date'], dayfirst=True)
        time = pd.to_datetime(row['Time'], format='%H:%M:%S')
        return ('pot' in row['Type'].lower()
                and date.day == 1
                and time.hour < 2)

    is_interest = is_interest_by_description if args.use_description else is_interest_by_timestamp

    total_interest = 0.0
    for _, row in csv.iterrows():
        if pd.isna(row['Money In']):
            continue
        if not is_interest(row):
            continue

        amount = float(row['Money In'])
        total_interest += amount
        print(f"{row['Date']} {amount:.2f}")

    print(f"\nTotal interest: {total_interest:.2f}")
