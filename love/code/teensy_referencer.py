import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta, timezone
import util as ut

sipm1_df = pd.read_csv('dat_old/SIPM1R.csv', low_memory=False)
sipm2_df = pd.read_csv('dat_old/SIPM2F.csv', low_memory=False)

sipm2_c = sipm2_df.copy()

print("sipm1", sipm1_df["microseconds_since_boot"].min())
print("sipm2", sipm2_df["microseconds_since_boot"].min())
print()
print("sipm1", sipm1_df["microseconds_since_boot"].max())
print("sipm2", sipm2_df["microseconds_since_boot"].max())

sipm1_df = sipm1_df[sipm1_df["microseconds_since_boot"].gt(1670861)]
sipm1_df = sipm1_df[sipm1_df["microseconds_since_boot"].lt(20206038013)]

sipm1_df.sort_values(by="microseconds_since_boot")
sipm2_df.sort_values(by="microseconds_since_boot")

print()
print("sipm1", sipm1_df["microseconds_since_boot"].size)
print("sipm2", sipm2_df["microseconds_since_boot"].size)

sipm1_df.to_csv("dat_old/T1_F.csv", index=False)
sipm2_df.to_csv("dat_old/T2_F.csv", index=False)

i = 0
j = 0
headers_1 = [f"sipm_{k:02d}_trigger_df1" for k in range(1, 17)]
headers_2 = [f"sipm_{k:02d}_trigger_df2" for k in range(1, 17)]

checksum = []

matched = pd.merge(
    sipm1_df,
    sipm2_df,
    on="microseconds_since_boot",
    how="inner",
    suffixes=("_df1", "_df2")
)

for _, row in matched.iterrows():
    val = 0
    for h in range(16):
        if (int(row[headers_1[h]]) == int(row[headers_2[h]])):
            val += 1
    print(row)
    checksum.append(val / 16)


checksum = pd.Series(checksum)

print(checksum)

print("statistics:")
print("total rows: ", int(checksum.size))
print("matched rows: ", int((checksum == 1).sum()))
print("14 triggers match: ", int((checksum == 0.875).sum()))

matched.to_csv("dat_old/matched.csv", index=False)
checksum.to_csv("dat_old/checksum.csv", index=False)

col2_fig = plt.figure(figsize=(12, 8))
plt.title("Microseconds Since Boot vs UTC Time")
plt.plot(sipm2_c["utc_time"], sipm2_c['microseconds_since_boot'], color='tomato')
plt.ylabel("microseconds since boot (us)")
plt.xlabel("time (utc)")
plt.savefig("dat_old/utcvsmsb.png")
plt.close()
