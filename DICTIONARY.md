# Data dictionary · v1.1.0

[Machine-readable schema and SHA-256 hashes](catalog.json) · [Sources](NOTICE.md)

The same table names apply to CSV and Parquet. A blank CSV field maps to null. Dates are inclusive, in local reporting calendars. Dates of events, publication and snapshot collection can differ.

## Activity and equipment

The three **activity** tables cover 15 indicators on the same calendar. Each row of **activity_daily** corresponds to a target day. **activity_weekly** and **activity_monthly** contain daily means, rounded to one decimal. In contrast, the original **weekly** and **monthly** tables contain observed subtotals. Join the tables on both period boundaries.

| Field | Source measure | Unit per day |
|---|---|---|
| kamikaze_drones | One-way attack drones reported in Ukrainian morning summaries | units |
| shellings_total | Total shelling incidents | incidents |
| guided_bombs | Guided aerial bombs (KAB) | units |
| air_strikes | Air strikes | strikes |
| mlrs_shellings | Multiple-launch rocket system fire | incidents |
| missile_strikes | Missile strikes, counted by strike | strikes |
| ua_targets_total | Reported targets of Ukrainian strikes | targets |
| contacts | Combat engagements, same series as daily.contacts | engagements |
| la_fpv, la_lancet, la_umpk | LostArmour statistics for the respective tags | listed episodes |
| ru_uav_losses | Reported Russian UAV losses | units |
| ru_artillery_losses | Reported Russian field artillery losses | units |
| ru_tank_apc_losses | Sum of tank and armored combat vehicle increments | vehicles |
| ru_vehicle_losses | Combined vehicles and fuel tanks category | units |

**Morning reports.** The first seven fields come from Ukrainian summaries of the preceding 24 hours. The first six describe reported Russian activity. They can overlap. Do not sum them. The seventh counts reported targets, without assessing outcomes. morning_report_date is the corresponding reporting slot. morning_status distinguishes full text (observed), a short post (short_post_only) and no report available (not_observed). morning_url points to the selected source when available. Qualifiers retain exact, greater_than, approx and zero_stated wording. Exact describes precision in the report. Silence on a measure leaves it blank. Contacts have a separate selection rule, including some intraday reports, in contacts.csv.

**Video statistics.** The three chart series use video_daily.published. To reproduce the chart, an absent tag-day within 2024-05-01 to 2026-12-03 is set to zero in activity_daily only. These zeros do not confirm the absence of an event or a post. Outside that window the series are blank. Use video_daily to keep absent rows distinct. Neither the number of unique videos nor the number of verified losses can be inferred from these counts.

**Equipment.** The source is [Petro Ivaniuk's pinned compilation of Ukrainian reports](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/blob/dd0e2f68e1b8b74c1139ee0cd9af2d4985e36481/data/russia_losses_equipment.json). The comparison date is one day before equipment_report_date. Daily changes use adjacent cumulative figures. The first four irregular dates, unavailable differences and negative corrections are blank. Tank and armored vehicle increments must both exist. Negative corrections are screened after the two increments are added. The combined vehicle series begins on 2022-04-30. The last equipment target date is 2026-12-02. These are reported changes and their sum can differ from the net cumulative change.

**Averages.** Each field has a matching _days count of nonblank daily values, including chart zeros. Weekly periods run Saturday through Friday. To match the original chart, means require at least three values per week and five per month. Missile strikes require just one value. The partial month of December 2026 also requires just one. For direct comparisons, inspect day counts and align the underlying dates before calculating new statistics.

## Collection dates

**source_dates** gives the provenance of the series and the unchanged v1.0.0 roster files. The tables field is a space-separated list of table names. component identifies the indicator or source subset. acquired_from and acquired_to give an acquisition window, a single logged response time, or a date-only snapshot. Timestamps carry a UTC offset or Z. Date-only values preserve the original reporting precision. compiled_at gives extraction or compilation time where recorded. Empty timestamps are unknown. No file modification dates were used to infer collection times.

coverage_start and coverage_end describe the reference window specified in the notes or the first and last populated days for an activity indicator. series_days counts populated calendar days for that indicator, including any chart zero-fill. These fields are independent of collection time. The release date is 2026-12-15. The underlying snapshots were not refreshed for this release.

## Calendar tables

**daily** has one row per date. Use `date` to join contacts, area and ru_reports. For ua_reports use `target_date`.

- `ua_claim_ru_increment` is the Ukrainian report's increment for Russian personnel. `ru_claim_ua_sum` is the sum of selected Russian daily headline numbers for Ukrainian personnel. Both carry the qualifications described below.
- `contacts` is the GSUA combat engagement count. `attacks_repelled` is the earlier attack-repulsion measure. They are separate indicators.
- `occupied_km2` is area in square kilometres from [DeepStateMap.live](https://deepstatemap.live/). `change_km2` is today minus yesterday, only where both dates have measurements. A positive difference means a larger mapped area.
- `ual_deaths` and `ual_missing` count eligible UALosses records. `missing_direct` (1,903 records) and `missing_linked` (80,287) partition the latter. Counts end at the last accepted date in each series. Within that window, zero means no eligible row dated that day. Reporting delays and selection affect both.

**weekly** (Saturday–Friday) and **monthly** (calendar) use `period_start`, `period_end` and `days` within the observed window. End periods can be short. Each `*_subtotal` uses only the days represented by `*_days`. For `ua_claim_ru_subtotal`, coverage is `ua_days`. For `ru_claim_ua_sum`, coverage is `ru_daily_days + ru_period_days`. The latter uses selected non-overlapping period reports wholly within the window in place of daily reports. A cross-boundary period is never prorated. Weekly values need not sum to a calendar month. Do not add multi-day and daily releases.

## Personnel reports

**ua_reports** · One row per comparison day. `report_date` is the morning report date, `target_date` the previous day, a comparison convention. `personnel_increment` comes from an explicit figure in the report (`official_stated`) or secondary compilation (`alternate_increment`). Four early dates have irregular cumulative reporting and the final day lacks the next morning's figure. `cumulative_reported_mirror` is a secondary running total. `official_cumulative_checked` is filled where checked in primary material. Associated URL columns identify the sources. Revisions can make increments differ from changes in the cumulative total.

**ru_reports** · One row per date, Moscow calendar. **ru_periods** · One row per published regular multi-day period. `reported_numbers_sum` adds numeric parts as printed. `stated_min` and `stated_max` apply the wording as integer inequalities, with open bounds left empty. Approximate wording can leave both blank. These bounds concern the wording only. `group_count` counts reporting groups. URL lists are space separated. `covering_official_period_urls` identifies multi-day coverage.

| coverage | Meaning |
|---|---|
| group_complete / group_partial | Six reporting groups represented / only some represented |
| early_report_scope_unverified | Earlier reports with uncertain scope |
| official_period_only | Covered by a multi-day report only |
| no_number_found | Report obtained, no number adopted |
| not_observed | No regular report located |

**ru_claims** · One number mentioned in a report. Report dates describe its heading. Claim dates describe the individual statement where known. `series` separates regular and Kursk reports, which may overlap. `reported_group_ru` is the reporting group label. `category` describes the type of reported loss. `qualifier` modifies `value_personnel` (at most, greater than, stated number or approximate). `included_in_report` is a 0/1 within-report decision. Multiple reports and mirrors may describe the same period. Summing this table would double count.

## Strength and authorized posts

**manpower** · One published or derived observation. Join `source_id` to **sources** for the title, author or organization, publication date at available precision and link. Observation IDs identify rows, not independent witnesses. Two observations can cite the same statement.

- `country` is the force described. `series` groups selected observations into Ukrainian national strength, Russian theater strength, front-line strength on either side, Ukrainian mobilization and Russian contracting. It is empty for supplementary indicators. `role` marks core observations, proxies and context.
- Read `metric`, `scope`, `aggregation`, `unit` and `note_ja` together. The observation months are `period_start` and `period_end`. A point within a quarter is not a quarterly average. Contracts and bonus payments may count the same intake. Proceedings are cases.
- `value_type` distinguishes estimates, official reports, targets, bounds and ranges. `value` can be blank where only bounds are available. `monthly_equivalent`, `monthly_low`, `monthly_high` are supplied conversions where available. No intervening months are imputed.

**authorized** · Selected national staffing laws and decrees. `act` is the instrument identifier. `adopted` and `effective` distinguish the act date from entry into force. `military_posts` is a subset of `total_posts`. RU rows cover the baseline at the start of 2022 and subsequent staffing decrees located through September 2026. Ukraine's amended Law 235-VIII, articles 1–2, provides for additional mobilized personnel during a special period. Its baseline alone cannot measure wartime force size. Sources are linked by row.

## Front-line indicators

**contacts** · One day, Kyiv time. `metric_type` separates combat engagements, attacks repelled, text without a stated total and unobserved reports. `basis` distinguishes the next morning's 24-hour report from earlier intraday figures (suffix indicates hour). `qualifier` records exact, approximate or greater-than wording. **sectors** · One day and Ukrainian sector label `sector_uk`. Sector reporting changes over time. The reported subset may not add up to the national total.

**area** · One selected map snapshot per observed date from 2022-04-03 through 2026-10-22. `file_id` is an archive reference. The occupied class was dissolved, clipped to a fixed Ukrainian land mask and measured on the WGS84 ellipsoid. Gray zones are excluded. Coverage and map corrections can change the result. The figures are derived measurements, not a measure of gross advances or a complete legal classification of territory.

**video_entries** · One collected LostArmour episode. `entry_id` is local to the release. `tag` preserves the publisher's category. `collection` identifies the listing or map feed. The date is assigned by the publisher, not the upload date. Multiple episodes can appear on a page, and pages can occur under more than one tag.

**video_daily** · One observed date and tag. `published` is the publisher's daily statistic. `collected` counts the local entries with usable dates. Missing combinations remain unknown. For the FPV tag only 1,457 detail records were collected versus 100,047 in the site series. A malformed date in each input is retained as null. The published null-date row contributes one to 112,792 across all rows. The 14,203 collected entries include 14,202 with a valid date. Counts measure coverage of published material, not validated events.

## Source records and experimental linkage

**records** · One listing in the August 2026 UALosses (UA) or LostArmour (LA) snapshots. `record_id` is unique within this release. `status` is the source listing at `snapshot_date`. KIA means listed dead and MIA means listed missing. No independent determination of combat death is implied.

- `death_date` is retained for an interpretable reported death date. `death_date_semantics` distinguishes it from publication and ambiguous parenthesized dates. `published_on` stores publication dates where identified. `missing_or_publication` is the LA missing field and can refer to publication.
- To reconstruct `daily`, select UA rows with nonempty `ual_series_date` and group by that date and source status. For deaths, `ual_basis` is reported, ambiguous, undated or before_window. For missing entries the order is to exclude a linked death or later death listing, prefer a direct disappearance date from the October detail check, then use an L1a match with one LA missing entry. The remaining records are undated. Direct and linked dates have different meanings.
- The UA death snapshot was taken on 1 August, UA and LA missing snapshots on 3 August and LA death snapshot on 24 August. The snapshots can disagree.

**groups** · One candidate group (`group_id`) from a 20 October 2026 linkage. Cross-list scores of at least 0.99 and exact within-list name-key and birth-date matches formed connected components. Group status is KIA if any source row is listed dead, otherwise MIA. Counts `ua_kia`, `ua_mia`, `la_kia`, `la_mia` add up to `n_records`. Name, birth-date and death-date conflict indicators are binary. A zero does not establish identity.

| link_class | Meaning |
|---|---|
| L1a | Two records, exact name and birth date, compatible reported death dates and no outside candidate scoring at least 0.5 |
| L1b | Other linked group without such an outside candidate |
| L1c | Linked group with an outside candidate scoring at least 0.5 |
| L2 / L3 / L4 | Singleton with best candidate score of 0.5–<0.99, 0.05–<0.5, or below 0.05 including no candidate |

**wartears** · Separate WarTears (WT) extract dated 12 August 2026. Includes all 56,991 rows tagged dead or missing. Death tag takes precedence when both occur, with `also_missing` indicating both. No cross-source group assigned. Never add this count to the other roster totals.

**names** · One row per `record_id`, joined to either records or wartears. `listed_name` is the main name in the processed source, including transliteration or encoding repair where applicable. 5,176 WT rows lack a name. A leading apostrophe protects spreadsheet readers where a source value starts with a formula character. Names can be incomplete, shared or mistaken. Never join on names alone.
