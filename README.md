# Russia–Ukraine war data

[日本語ガイド](GUIDE.ja.md) · [Data dictionary](DICTIONARY.md) · [Sources and reuse](NOTICE.md) · [Release v1.0.0](https://github.com/kimmi0815/ukraine-war-data/releases/tag/v1.0.0)

Compare personnel reports, manpower, front-line activity, territorial change and Ukrainian roster listings. This is a **fixed research snapshot** compiled on 15 December 2026. Each series has its own observation window.

**Start with [monthly.csv](data/monthly.csv)** for totals alongside coverage, or [daily.csv](data/daily.csv) for the 1,744-day calendar. A blank is unavailable. A zero is an observed or counted zero within the source frame. Reported personnel losses can include wounded personnel. Missing listings must be kept separate from deaths.

| Download | CSV for spreadsheets | Parquet for analysis |
|---|---|---|
| National series, official reports and sector tables | [Series CSV](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/series-csv.zip) | [Series Parquet](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/series-parquet.zip) |
| Ukrainian listings and experimental linkage | [Roster CSV](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/roster-csv.zip) | [Roster Parquet](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/roster-parquet.zip) |
| Names as listed by source, separate from linkage | [Name CSV](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/names-csv.zip) | [Name Parquet](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/names-parquet.zip) |

## What can I compare?

| Question | Tables | Coverage |
|---|---|---|
| How do the two sides report personnel losses? | [Ukraine reporting on Russia](data/ua_reports.csv) · [Russia reporting on Ukraine](data/ru_reports.csv) · [Multi-day reports](data/ru_periods.csv) · [Claim details](data/ru_claims.csv) | 2022-02-24 to 2026-12-03. Daily numbers on 1,739 and 1,525 days, respectively |
| How did force size and recruitment change? | [Manpower](data/manpower.csv) · [47 sources](data/sources.csv) · [Authorized posts](data/authorized.csv) | 123 observations and nine legal baselines or changes. Authorized posts differ from actual strength |
| What happened along the front? | [Contacts](data/contacts.csv) · [Sectors](data/sectors.csv) · [Occupied area](data/area.csv) | 1,292 contact days, 8,813 sector rows and 1,536 area measurements derived from [DeepStateMap.live](https://deepstatemap.live/). No front-line geometry |
| What did LostArmour list? | [Daily by tag](data/video_daily.csv) · [Collected episodes](data/video_entries.csv) | May 2024 to 3 December 2026. 14,203 metadata rows. Coverage varies sharply by tag |
| When were deaths and disappearances listed? | [Daily](data/daily.csv) · [Weekly](data/weekly.csv) · [Monthly](data/monthly.csv) | 91,979 dated UALosses death records through 16 June 2026 and 82,190 missing records through 18 July 2026 |
| How do sources overlap? | Release tables `records`, `groups`, `wartears`, `names` | August 2026 snapshots. 399,001 UALosses and LostArmour records in 225,487 tentative groups. 56,991 WarTears records kept separate |

## Read the data

CSV uses UTF-8 with a byte order mark, comma delimiters and ISO dates. In Excel, import via **Data → From Text/CSV** and keep IDs and month labels as text. Parquet stores dates and numbers with explicit types.

```python
import pandas as pd

url = "https://raw.githubusercontent.com/kimmi0815/ukraine-war-data/v1.0.0/data/monthly.csv"
df = pd.read_csv(url, parse_dates=["period_start", "period_end"])
complete = df[df.contacts_days == df.days]
print(complete[["period_start", "contacts_subtotal"]].tail())
```

For a download that can be checked offline, extract a ZIP and run `python3 verify.py` in its folder. [catalog.json](catalog.json) lists each column, type, row count and file hash. [SHA256SUMS](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/SHA256SUMS) covers the ZIPs.

**A listing documents a source claim at the snapshot date.** Linkage can miss matches or merge different people. Never infer a person's current status from a model group. Use the source record for attribution. See [corrections](NOTICE.md#corrections) before reporting a possible error.

Cite as *kimmi0815, Russia–Ukraine war data, v1.0.0 (2026-12-15)*, with the table, observation window and original sources. Versioned releases freeze the inputs for comparison. Corrections should identify the affected version.
