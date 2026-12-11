# Campus Data Pipeline: Project Write-up

## 1. The problem
A college department tracks attendance and internal marks in separate
spreadsheets kept by different teachers. The files use different column
names, ID formats, name styles and date formats, and contain duplicates,
typos and missing values. Because of this, the office could not answer a
simple question: which students are falling behind?

*Note: the data in this project is synthetic. I generated it to reproduce the
problems a real department's files typically have, so no real student
information is used.*

## 2. What I built
A pipeline that takes three messy files (two attendance sheets and one marks
sheet), cleans them, loads them into PostgreSQL, and flags students at risk.
The results are available through a REST API and shown on a dashboard.
The whole thing can be rebuilt from raw files with a few commands.

![Dashboard](dashboard.png)

## 3. What I found in the data
| Problem | Size |
|---|---|
| Student IDs written in different forms | 30 students appeared under 83 different spellings in one file |
| Student names with case, spacing, order and typo variations | 176 distinct spellings for 30 students |
| Exact duplicate rows | 38 (15 + 15 attendance, 8 marks) |
| Impossible dates (e.g. 31/02/2026) | 3 |
| Attendance written 8 ways (Yes, y, present, absent...) | 2 meanings |
| Blank attendance entries | 43 |
| Marks entered as "AB", blank, or above the maximum of 20 | internal 1: 12 / 9 / 3, internal 2: 16 / 6 / 8 |
| Subject names in 9 spellings | 3 subjects |

## 4. Decisions and assumptions
- **Blank attendance is kept as unknown**, not treated as absent, and is
  excluded from attendance percentages. Counting blanks as absences would
  unfairly lower a student's attendance. *To confirm with the department.*
- **"AB" and marks above 20 are treated as missing.** I did not cap them at
  20, because that would invent a mark.
- **Rows with impossible dates are dropped**, and the pipeline prints how many.
- **At risk = attendance under 65% and average mark under 12 out of 20.**
  These thresholds are a starting point, to be agreed with the department.

## 5. Result
- 60 students, 2,337 attendance rows and 180 marks rows after cleaning
- 11 students flagged as at risk
- 6 automated tests covering the cleaning rules
- One of those tests caught a real bug: 12 marks rows had lost their subject
  because of a mismatch in one spelling. Fixing it and reloading restored all
  60 rows for each subject.

## 6. What I would do next
- Run it on a real, anonymized department export
- Show attendance trends over time and per subject
- Send the at-risk list to teachers automatically each week
- Package it with Docker so it runs on any machine