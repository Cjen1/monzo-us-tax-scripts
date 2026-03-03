#!/usr/bin/env python

import pandas as pd
import sys
import re
import math

csv = pd.read_csv(sys.argv[1])
regex = sys.argv[2]

for idx, row in csv.iterrows():
    if csv['Money In'].isna()[idx] or csv['Name'].isna()[idx]:
        continue

    match = re.search(regex, row['Name'])
    if match is not None:
        print(row['Date'], row['Money In'])
