import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta, timezone
import util as ut

altitude_df = pd.read_csv('data/ALT_Flight.csv', low_memory=False)
sipm2_df = pd.read_csv('data/SIPM2_Flight.csv', low_memory=False)
payload_temp_df = pd.read_csv('data/PLD_TEMP_Flight.csv', low_memory=False)
temp_df = pd.read_csv('data/TEMP_Flight.csv', low_memory=False)

sipm08_df = pd.read_csv('data/SIPM08_Flight.csv', low_memory=False)
sipm14_df = pd.read_csv('data/SIPM14_Flight.csv', low_memory=False)
sipm16_df = pd.read_csv('data/SIPM16_Flight.csv', low_memory=False)

altitude_df["utc_time"] = pd.to_datetime(altitude_df["utc_time"])
sipm2_df["utc_time"] = pd.to_datetime(sipm2_df["utc_time"])
payload_temp_df["utc_time"] = pd.to_datetime(payload_temp_df["utc_time"])
temp_df["utc_time"] = pd.to_datetime(temp_df["utc_time"])

sipm08_df["utc_time"] = pd.to_datetime(sipm08_df["utc_time"])
sipm14_df["utc_time"] = pd.to_datetime(sipm14_df["utc_time"])
sipm16_df["utc_time"] = pd.to_datetime(sipm16_df["utc_time"])

sipm08_df = sipm08_df.sort_values(by="utc_time")
sipm14_df = sipm14_df.sort_values(by="utc_time")
sipm16_df = sipm16_df.sort_values(by="utc_time")

altitude_df = altitude_df.sort_values(by="utc_time")

sipm08_df = sipm08_df[sipm08_df["trigger"].gt(0)]
sipm14_df = sipm14_df[sipm14_df["trigger"].gt(0)]
sipm16_df = sipm16_df[sipm16_df["trigger"].gt(0)]

print(sipm08_df)

sipm08_df.to_csv("data/SIPM08_Flight.csv")
sipm14_df.to_csv("data/SIPM14_Flight.csv")
sipm16_df.to_csv("data/SIPM16_Flight.csv")

sipm14_df["utc_time"] = sipm14_df["utc_time"] + timedelta(hours=6)

alt_2 = altitude_df[altitude_df['utc_time'].gt(datetime.fromisoformat("2026-09-02 13:45:00.000000+00:00"))]
#alt_2 = altitude_df.copy()
sipm14_df = sipm14_df[sipm14_df['utc_time'].gt(datetime.fromisoformat("2026-09-02 13:45:00.000000+00:00"))]

plt.rcParams.update({
    'axes.titlesize': 20,    # Subplot title
    'axes.labelsize': 16,    # X and Y axis labels
    'xtick.labelsize': 13,   # X-axis tick numbers
    'ytick.labelsize': 13,   # Y-axis tick numbers
    'legend.fontsize': 13,   # Legend text
    'figure.titlesize': 20   # Main figure suptitle
})


cps08 = (
    sipm08_df.set_index("utc_time")["trigger"]
      .resample("1min")
      .sum(min_count=1)
      .rename("counts_per_minute")
      .reset_index()
)

cps08.dropna(inplace=True)

cps14 = (
    sipm14_df.set_index("utc_time")["trigger"]
      .resample("3min")
      .sum(min_count=5)
      .rename("counts_per_minute")
      .reset_index()
)

cps14.dropna(inplace=True)
cps14.sort_values(by="utc_time")

alt_2 = altitude_df[altitude_df['utc_time'].gt(datetime.fromisoformat("2026-09-02 13:45:00.000000+00:00")) & altitude_df['utc_time'].lt(datetime.fromisoformat("2026-09-02 16:15:00.000000+00:00"))]

cps14 = cps14[cps14['utc_time'].gt(datetime.fromisoformat("2026-09-02 13:45:00.000000+00:00")) & cps14['utc_time'].lt(datetime.fromisoformat("2026-09-02 16:15:00.000000+00:00"))]
sipm14_df = sipm14_df[sipm14_df['utc_time'].gt(datetime.fromisoformat("2026-09-02 13:45:00.000000+00:00")) & sipm14_df['utc_time'].lt(datetime.fromisoformat("2026-09-02 16:15:00.000000+00:00"))]

cps16 = (
    sipm16_df.set_index("utc_time")["trigger"]
      .resample("1min")
      .sum(min_count=1)
      .rename("counts_per_minute")
      .reset_index()
)

cps16.dropna(inplace=True)

#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================

df_cps = cps08.copy()
df_altitude = altitude_df.copy()

fig, ax1 = plt.subplots(figsize=(12, 6))
ax2 = ax1.twinx()

line1, = ax1.plot(
    df_cps["utc_time"],
    df_cps["counts_per_minute"],
    color="tab:blue",
    label="Counts per Minute"
)

line2, = ax2.plot(
    df_altitude["utc_time"],
    df_altitude["altitude"],
    color="tab:orange",
    label="Altitude"
)

ax1.set_xlabel("Time (UTC)")
ax1.set_ylabel("Counts per Minute", color="tab:blue")
ax2.set_ylabel("Altitude (ft)", color="tab:orange")

ax1.tick_params(axis="y", labelcolor="tab:blue")
ax2.tick_params(axis="y", labelcolor="tab:orange")

ax1.xaxis.set_major_formatter(
    mdates.DateFormatter("%H:%M:%S", tz=timezone.utc)
)

ax1.legend(handles=[line1, line2], loc="upper left")
ax1.grid(alpha=0.3)

fig.autofmt_xdate()
fig.tight_layout()
fig.suptitle("Channel 08 Counts per Minute and Altitude vs Time")
plt.savefig("cpm_alt08.png")
plt.close()

#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================

df_cps = cps14.copy()
df_altitude = alt_2.copy()

fig, ax1 = plt.subplots(figsize=(12, 6))
ax2 = ax1.twinx()

line1, = ax1.plot(
    df_cps["utc_time"],
    df_cps["counts_per_minute"],
    color="tab:purple",
    label="Counts per Minute"
)

line2, = ax2.plot(
    df_altitude["utc_time"],
    df_altitude["altitude"],
    color="tab:green",
    label="Altitude"
)

ax1.set_xlabel("Time (UTC)")
ax1.set_ylabel("Counts per Minute", color="tab:purple")
ax2.set_ylabel("Altitude (ft)", color="tab:green")

ax1.tick_params(axis="y", labelcolor="tab:purple")
ax2.tick_params(axis="y", labelcolor="tab:green")

ax1.xaxis.set_major_formatter(
    mdates.DateFormatter("%H:%M:%S", tz=timezone.utc)
)

ax1.legend(handles=[line1, line2], loc="upper left")
ax1.grid(alpha=0.4)

fig.autofmt_xdate()
fig.suptitle("Channel 14 Counts per Minute and Altitude vs Time")
plt.savefig("cpm_alt14.png")
plt.close()

#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================

df_cps = cps16.copy()
df_altitude = altitude_df.copy()

fig, ax1 = plt.subplots(figsize=(12, 6))
ax2 = ax1.twinx()

line1, = ax1.plot(
    df_cps["utc_time"],
    df_cps["counts_per_minute"],
    color="tab:blue",
    label="Counts per Minute"
)

line2, = ax2.plot(
    df_altitude["utc_time"],
    df_altitude["altitude"],
    color="tab:orange",
    label="Altitude"
)

ax1.set_xlabel("Time (UTC)")
ax1.set_ylabel("Counts per Minute", color="tab:blue")
ax2.set_ylabel("Altitude (ft)", color="tab:orange")

ax1.tick_params(axis="y", labelcolor="tab:blue")
ax2.tick_params(axis="y", labelcolor="tab:orange")

ax1.xaxis.set_major_formatter(
    mdates.DateFormatter("%H:%M:%S", tz=timezone.utc)
)

ax1.legend(handles=[line1, line2], loc="upper left")
ax1.grid(alpha=0.3)

fig.autofmt_xdate()
fig.tight_layout()
fig.suptitle("Channel 16 Counts per Minute and Altitude vs Time")
plt.savefig("cpm_alt16.png")
plt.close()

#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================

sipm_fig08 = plt.figure(figsize=(12, 6))

plt.title("SiPM 8: Counts vs Time")
plt.plot(sipm08_df['utc_time'], sipm08_df["trigger"].cumsum(), label="SiPM 8", color='red')
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
plt.xlabel("UTC Time")
plt.ylabel("Counts")

plt.savefig('countsvstime08.png')
plt.close()

#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================

sipm_fig14 = plt.figure(figsize=(12, 6))

plt.title("SiPM 14: Counts vs Time")
plt.plot(sipm14_df['utc_time'], sipm14_df["trigger"].cumsum(), label="SiPM 14", color='purple')
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
plt.xlabel("UTC Time")
plt.ylabel("Counts")

plt.savefig('countsvstime14.png')
plt.close()

#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================

sipm_fig16 = plt.figure(figsize=(12, 6))

plt.title("SiPM 16: Counts vs Time")
plt.plot(sipm16_df['utc_time'], sipm16_df["trigger"].cumsum(), label="SiPM 16", color='red')
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
plt.xlabel("UTC Time")
plt.ylabel("Counts")

plt.savefig('countsvstime16.png')
plt.close()

#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================
#================================================================================================================================================================

sensor_fig = plt.figure(figsize=(12, 6))

temp_df = temp_df[temp_df['utc_time'].lt(datetime.fromisoformat("2026-09-02 16:30:00.000000"))]
payload_temp_df = payload_temp_df[payload_temp_df['utc_time'].lt(datetime.fromisoformat("2026-09-02 16:30:00.000000+00:00"))]

plt.title("Temperature vs Time")
plt.plot(temp_df['utc_time'], temp_df["external_temperature"], label="Ambient Temperature", color='red')
plt.plot(temp_df['utc_time'], temp_df["internal_temperature"], label="Internal Temperature", color='skyblue')
plt.plot(payload_temp_df['utc_time'], payload_temp_df["temperature"], label="Payload Temperature", color='purple')
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
plt.xlabel("UTC Time")
plt.ylabel("Temperature (C)")
plt.legend()

plt.savefig('temps.png')
plt.close()

