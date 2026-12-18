How big are the 2025-26 cuts to the US federal workforce against 85 years of history? This dataset gives federal government civilian employment for every month since January 1939, with and without the Postal Service, from the Bureau of Labor Statistics. It is updated monthly.

## What stands out

- **The federal workforce is the smallest since 1966.** It employed 2.67 million civilians in November 2026, about 340,000 fewer than in January 2025 (3.01 million), and fewer than in any month since May 1966.
- **Outside the Postal Service the cut is 14%.** Federal jobs excluding the Postal Service fell from 2.41 million to 2.07 million, the lowest since early 2009. The Postal Service, with about 600,000 jobs, barely changed.
- **The steepest fall since the Second World War.** Leaving aside the temporary census workers hired and let go around each count, no stretch of 22 months since the demobilisation of 1945-47 has seen federal employment outside the Postal Service fall this far.
- **The workforce had hardly grown for decades.** Federal civilian jobs numbered about 2.6 million at the start of 1966 and about 3 million in January 2025, while the US population grew by about 145 million.

## Data

- `data/federal-employment.csv`: one row per month from January 1939, with federal civilian jobs in total, excluding the Postal Service, and in the Postal Service. Values are seasonally adjusted counts of jobs (BLS publishes them in thousands). BLS adjusts each series on its own, so the two parts do not add up exactly to the total (within 500 jobs since 1990, more before 1970, when the Postal Service series keeps a December spike from the Christmas rush). The latest two months are preliminary.

## Method and caveats

The figures come from the BLS Current Employment Statistics survey of employers, for the pay period including the 12th of each month. They count civilian jobs only: the armed forces are not included, and neither are the CIA, the National Security Agency and other intelligence agencies, which BLS leaves out of its federal figures. A count of jobs, not people, so a person with two federal jobs counts twice. Staff on paid administrative leave or in deferred resignation stay on the payroll, and in the count, until they leave it, so cuts show up in the data when people come off the payroll rather than when they are announced. BLS revises the last two months each month and the last few years once a year, at its annual benchmark, so recent values here change slightly over time. Furloughed workers paid during the October-November 2025 shutdown were counted as employed.

## Source and licence

US Bureau of Labor Statistics, [Current Employment Statistics](https://www.bls.gov/ces/), series CES9091000001 (federal), CES9091100001 (federal except Postal Service) and CES9091912001 (Postal Service), from the BLS Public Data API, retrieved 18 December 2026 and archived in `archive/`. BLS data are works of the US federal government and in the public domain in the United States (17 U.S.C. 105); BLS asks to be credited as the source.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) runs on the 12th of each month, after the BLS jobs report, re-downloads the three series (`scripts/fetch.sh`), rebuilds the CSV (`scripts/build.py`) and commits it when it changes, after a data check.
