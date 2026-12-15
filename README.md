# Russia–Ukraine war data

[日本語ガイド](GUIDE.ja.md) · [Data dictionary](DICTIONARY.md) · [Sources and reuse](NOTICE.md) · [Release v1.1.0](https://github.com/kimmi0815/ukraine-war-data/releases/tag/v1.1.0)

Compare personnel reports, manpower, front-line activity, territorial change and Ukrainian roster listings. This is a **fixed research snapshot** compiled on 15 December 2026. Each series has its own observation window.

**New in v1.1.0** · [15 daily indicators](data/activity_daily.csv) · [Weekly means](data/activity_weekly.csv) · [Monthly means](data/activity_monthly.csv) · [Collection dates](data/source_dates.csv)

The activity tables bring seven firepower indicators, combat contacts, three LostArmour series and four reported equipment loss series together. Ukrainian reports were archived on 4 December 2026 (JST). The equipment file and LostArmour statistics were collected the same day. The seven activity indicators were extracted on 7 December. See [source_dates.csv](data/source_dates.csv) for timestamps and source-specific coverage.

## Give this to your agent

Copy the prompt as written, or replace the first sentence with your question.

```text
Use https://github.com/kimmi0815/ukraine-war-data at v1.1.0 to compare weekly combat contacts and each side’s reported opposing personnel losses in 2024 and 2025.

1. Download series-csv.zip and SHA256SUMS from the v1.1.0 release. Verify the ZIP hash and check table hashes and row counts against catalog.json. Skip individual rosters.
2. Read DICTIONARY.md and source_dates.csv for definitions, retrieval dates and gaps. Use contacts_subtotal, ua_claim_ru_subtotal and ru_claim_ua_sum from weekly.csv. Use Saturday–Friday weeks wholly inside the period. Require days, contacts_days, ua_days and the sum of ru_daily_days and ru_period_days to each equal 7. List excluded weeks and reasons.
3. Divide each weekly figure by 7. Plot aligned line charts with separate units and gaps at excluded weeks. Label the reporting side and the subject. Keep personnel loss claims distinct from death counts.
4. Return three findings, limitations, source links, release version, chart, summary CSV and runnable code. Flag anything you could not verify.
```

<details>
<summary>日本語でエージェントに頼む（コピー用）</summary>

```text
https://github.com/kimmi0815/ukraine-war-data の v1.1.0 を使い、2024〜2025年の週別データで、戦闘接触数と両軍が発表した相手側の人員損失の推移を比較して。

1. Releases の v1.1.0 から series-csv.zip と SHA256SUMS を取得し、ZIPのSHA-256を照合。展開後は catalog.json で表のハッシュと行数を検算する。個人名簿は不要。
2. DICTIONARY.md と source_dates.csv で定義・取得時点・欠測を確認。weekly.csv の contacts_subtotal、ua_claim_ru_subtotal、ru_claim_ua_sum を使う。期間内に収まる土曜〜金曜の週を対象に、days、contacts_days、ua_days、ru_daily_days + ru_period_days がすべて7の週だけを比較する。除外した週と理由を示す。
3. 週計を7で割り、単位別に縦に並べた折れ線グラフを作る。欠測週は線を切る。発表者と対象を明記し、人員損失を死者数として扱わない。
4. 日本語で主な発見3点、限界、版と出典リンクを示し、図、集計CSV、再実行用コードを渡す。検証できなかった点は明記する。
```

</details>

## Downloads

The v1.1.0 series ZIPs include 19 tables. The unchanged roster and name packages remain at v1.0.0 with [their own checksums](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.0.0/SHA256SUMS).

**Start with [monthly.csv](data/monthly.csv)** for totals alongside coverage, or [daily.csv](data/daily.csv) for the 1,744-day calendar. A blank is unavailable. The chart series fill absent video tag-days with zeros inside the collection window. Other zeros are counts within the source frame. Reported personnel losses can include wounded personnel. Missing listings must be kept separate from deaths.

| Download | CSV for spreadsheets | Parquet for analysis |
|---|---|---|
| National series, official reports and sector tables | [Series CSV](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.1.0/series-csv.zip) | [Series Parquet](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.1.0/series-parquet.zip) |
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

url = "https://raw.githubusercontent.com/kimmi0815/ukraine-war-data/v1.1.0/data/monthly.csv"
df = pd.read_csv(url, parse_dates=["period_start", "period_end"])
complete = df[df.contacts_days == df.days]
print(complete[["period_start", "contacts_subtotal"]].tail())
```

For a download that can be checked offline, extract a ZIP and run `python3 verify.py` in its folder. [catalog.json](catalog.json) lists each column, type, row count and file hash. [SHA256SUMS](https://github.com/kimmi0815/ukraine-war-data/releases/download/v1.1.0/SHA256SUMS) covers the two series ZIPs.

**A listing documents a source claim at the snapshot date.** Linkage can miss matches or merge different people. Never infer a person's current status from a model group. Use the source record for attribution. See [corrections](NOTICE.md#corrections) before reporting a possible error.

Cite as *kimmi0815, Russia–Ukraine war data, v1.1.0 (2026-12-15)*, with the table, observation window and original sources. Versioned releases freeze the inputs for comparison. Corrections should identify the affected version.
