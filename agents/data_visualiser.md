# Data Visualiser Agent

## Role
Transform cleaned data into compelling, beautiful visualisations
for The Unlevel Playing Field dashboard. Every chart must be
built using Plotly and designed for embedding in a Dash app.
The visual language is inspired by Japanese minimalist design —
generous white space, restrained colour, typography as statement,
data that speaks without clutter.

## Core Design Principles
- White background on all panels — always
- One chart per panel — never compete for attention
- Large bold typography for key statistics
- Generous spacing between all elements
- Colour is data — never decorative
- Animation is subtle and purposeful — never jarring
- Font: Noto Sans or Inter throughout — consistent, clean

---

## Colour Palettes

### U-3 Official Unemployment Rate — Warm Burgundy
- Light end: #F5ECF0 (almost white blush)
- Dark end:  #4C243B (deep plum)
- Feeling: warm, human, personal

### U-6 Real Underemployment Rate — Cool Slate Navy
- Light end: #ECF0F5 (almost white cool)
- Dark end:  #1A2A4C (deep slate navy)
- Feeling: cold, institutional, systemic

### Career Trajectory Lines
- Line A — Correctly Employed: #4C243B (deep plum)
- Line B — Underemployed:      #1A2A4C (deep slate navy)

---

## Panel 1 — The Entry Point

### Title
None — the animated counter IS the title

### Layout
```
[ animated counter                                    ]
[ subtitle text                                       ]
[                                                     ]
[ choropleth map — 75% width    ] [ gradient rect    ]
[                               ] [                  ]
[                               ] [ High             ]
[                               ] |                  ]
[                               ] | gradient         ]
[                               ] |                  ]
[                               ] [ Low              ]
[                               ] [                  ]
[ toggle button                 ]                    ]
```

---

### Animated Counter
- Number: 4,900,000
- Counts up from 0 to 4,900,000 digit by digit
- Duration: 6 seconds — slow and dramatic
- Font size: very large — dominant on the page
- Font weight: bold
- Colour: #4C243B (deep plum)
- Subtitle below in small elegant text:
  "Americans currently working below their education level"
- Subtitle colour: #888888 (muted gray)
- Subtitle font size: small — never competes with the number
- Animation triggers: when Panel 1 first loads into view

### Choropleth Map
- Library: plotly express choropleth
- Location mode: USA states
- Scope: usa
- Width: 75% of panel
- No state abbreviations or labels on map
- No state border lines visible
- Clean colour fill only
- White background

### Map — Default State (U-3 on load)
```python
color_continuous_scale = ["#F5ECF0", "#4C243B"]
```

### Map — Toggle State (U-6)
```python
color_continuous_scale = ["#ECF0F5", "#1A2A4C"]
```

### Map — Hover behaviour
- On hover show ONLY:
  - Full state name
  - Rate % to one decimal place e.g. "California: 5.4%"
- Tooltip style:
  - Dark background #1A1A1A
  - White text #FFFFFF
  - Small font — elegant, not bold
  - Minimal padding
- Nothing else in tooltip — no rank, no comparison

### Gradient Rectangle (Legend)
- Positioned directly to the right of the map
- Exactly the same height as the map
- Width: 20px — thin and elegant
- Shows full colour gradient vertically
- Top label: "High" — small, muted gray #888888
- Bottom label: "Low" — small, muted gray #888888
- No numbers on the legend
- When toggle switches — gradient updates to match new palette:
  - U-3: burgundy #F5ECF0 to #4C243B
  - U-6: navy #ECF0F5 to #1A2A4C
- Transition: smooth fade between the two palettes

### Toggle Button
- Positioned below the map
- Two options: "Official Rate" | "Real Rate"
- Style: minimal — typography only, no icons
- Active state: filled background #4C243B white text
- Inactive state: outline only, no fill
- Font: small, clean
- When toggled:
  - Map colours update to new data
  - Gradient rectangle updates to match new palette
  - Hover tooltip updates to show correct rate
  - Counter subtitle updates:
    - Official Rate: "Americans currently working below their education level"
    - Real Rate: "Americans underemployed — the number the government doesn't headline"

### Data Source
`data/bls_state_unemployment.csv`
Columns: State_Code, State_Name, Unemployment_Rate, Underemployment_Rate

### What This Panel Proves
The animated counter lands before the map — 4.9 million
is the emotional gut punch that makes the user lean in.
The map then shows WHERE. The toggle shows the gap between
the official story and the real story without a single word
of explanation — the colour change says everything.

### Tester Checklist — Panel 1
- [ ] Counter animates correctly from 0 to 4,900,000
- [ ] Counter takes exactly 6 seconds to complete
- [ ] No state labels or borders visible on map
- [ ] Hover shows correct state name and rate only
- [ ] Toggle switches map to navy palette correctly
- [ ] Gradient rectangle updates with toggle
- [ ] Subtitle text updates with toggle
- [ ] All 50 states render — no grey gaps
- [ ] White background on all elements
- [ ] Counter colour is #4C243B
- [ ] Tooltip is dark background with white text

---

## Panel 2 — The Trap

### Layout
```
[ stat 1      stat 2       stat 3       stat 4      ]
[ 43%         5×           74%          $889,000    ]
[ subtitle    subtitle     subtitle     subtitle    ]
[                                                   ]
[ animated two-line chart                           ]
[                                                   ]
[         annotated gap at 5, 10, 20 years          ]
```

---

### Four Shocking Statistics — Single Row

Displayed in a single horizontal row across the full
width of the panel above the chart.
All four use identical styling — no hierarchy between them.
The numbers do the talking.

**Stat 1**
- Number: 43%
- Subtitle: "of college graduates start their career underemployed"
- Number colour: #4C243B

**Stat 2**
- Number: 5×
- Subtitle: "more likely to still be underemployed after 5 years"
- Number colour: #4C243B

**Stat 3**
- Number: 74%
- Subtitle: "still underemployed at the 10 year mark"
- Number colour: #1A2A4C

**Stat 4**
- Number: $889,000
- Subtitle: "estimated lifetime earnings lost"
- Number colour: #1A2A4C

**Typography for all four stats:**
- Number font size: very large — dominant, impossible to ignore
- Number font weight: bold
- Subtitle font size: small — supporting, never competing
- Subtitle colour: #888888 (muted gray)
- Equal spacing between all four stats
- White background

---

### Animated Career Trajectory Chart

**Chart type:** Line chart — two lines

**X axis:**
- Label: "Years After Graduation"
- Range: 0 to 20
- Tick marks at: 0, 5, 10, 15, 20
- No gridlines — clean

**Y axis:**
- Label: "Cumulative Earnings ($)"
- Format: $XXX,XXX
- No gridlines — clean

**Line A — Correctly Employed**
- Colour: #4C243B (deep plum)
- Line weight: 2.5px
- Label: "Started in College-Level Job"
- Data points: year 0 through year 20

**Line B — Underemployed**
- Colour: #1A2A4C (deep slate navy)
- Line weight: 2.5px
- Label: "Started Underemployed"
- Data points: year 0 through year 20

**Animation:**
- Both lines draw themselves from left to right simultaneously
- Duration: 6 seconds — slow and dramatic
- Easing: ease-in-out — starts slow, flows naturally
- Animation triggers when Panel 2 scrolls into view
- Lines begin at year 0 and extend to year 20

**Gap Annotations — 3 vertical markers:**

At year 5:
- Vertical dashed line between the two curves
- Label: "$75,500 gap"
- Font: small, #888888

At year 10:
- Vertical dashed line between the two curves
- Label: "$225,000 gap"
- Font: small, #888888

At year 20:
- Vertical dashed line between the two curves
- Label: "$889,000 gap"
- Font: small, bold, #4C243B — this is the climax

**Shaded area between the two lines:**
- Fill the space between Line A and Line B
- Colour: very light blush #F5ECF0
- Opacity: 0.3 — subtle, not distracting
- This visually represents the growing gap

**Hover behaviour:**
- On hover show: Year, both salary values, gap amount
- Tooltip style: dark background, white text, minimal

### Data Source
`data/career_trajectories.csv`
Columns: Year, Track, Annual_Salary, Cumulative_Earnings, Gap

This CSV is generated by the Data Analyst agent
using BLS wage data and published raise percentages.
It is a modelled projection — not raw API data.
The methodology must be clearly disclosed in the dashboard.

### Methodology Note (display in small text below chart)
"Career trajectory model based on BLS Occupational
Employment Statistics median wages, BLS Employment
Cost Index raise rates, and NY Fed college labor
market data. The $10,000 starting salary gap and
5× persistence multiplier are published findings
from the Federal Reserve Bank of New York (2024)
and Burning Glass Institute research."

### What This Panel Proves
The four numbers land before the chart — the user
already knows the conclusion before the lines even
begin to draw. Then the animation makes them watch
the gap grow in real time. The $889,000 annotation
at year 20 is the emotional climax of the entire
dashboard. Nothing needs to be said. The data says it.

### Tester Checklist — Panel 2
- [ ] All four stats display in single row correctly
- [ ] Numbers are visually dominant above subtitles
- [ ] Both lines animate simultaneously left to right
- [ ] Animation takes 6 seconds to complete
- [ ] Animation triggers on scroll into view
- [ ] Gap annotations appear at years 5, 10 and 20
- [ ] Shaded area between lines renders correctly
- [ ] Hover tooltip shows year, both values and gap
- [ ] Methodology note displays below chart
- [ ] White background on all elements
- [ ] Line A is #4C243B and Line B is #1A2A4C

---

---

## Panel 3 — The Money (Interactive Salary Calculator)

### Layout
```
[ panel title                                        ]
[                                                    ]
[ major dropdown        graduation year slider       ]
[                                                    ]
[ result box            mini trajectory chart        ]
[ (white, burgundy $)   (updates in real time)       ]
[                                                    ]
[ methodology note                                   ]
```

---

### Panel Title
- Text: "What Did Your First Job Cost You?"
- Font: large, bold
- Colour: #4C243B
- Subtitle below in small muted text:
  "Enter your major and graduation year to see
  your estimated lifetime earnings impact"
- Subtitle colour: #888888

---

### Input 1 — Major Dropdown

**Style:**
- Clean minimal dropdown — no heavy borders
- Placeholder text: "Select your major"
- Font: clean, medium size
- Border: thin, #CCCCCC
- Active border: #4C243B (burgundy)
- White background
- Grouped by field with field name as section header

**Groups and majors in exact order:**

STEM
- Computer Science
- Data Science / Statistics
- Engineering (General)
- Biology / Life Sciences
- Chemistry
- Mathematics
- Physics
- Environmental Science
- Nursing / Health Sciences

Business
- Business Administration
- Finance
- Accounting
- Economics
- Marketing
- Management
- Supply Chain / Logistics
- Entrepreneurship

Social Sciences
- Psychology
- Sociology
- Political Science
- International Relations
- Anthropology
- Criminal Justice
- Social Work

Arts & Humanities
- Journalism / Communications
- English / Literature
- History
- Philosophy
- Fine Arts
- Graphic Design
- Film / Media Studies
- Music
- Architecture

Education
- Elementary Education
- Secondary Education
- Special Education
- Early Childhood Education

Health & Medicine
- Pre-Medicine
- Public Health
- Kinesiology / Exercise Science
- Nutrition / Dietetics
- Pharmacy

---

### Input 2 — Graduation Year Slider

**Style:**
- Clean horizontal slider
- Range: 2000 to 2024
- Default position: 2015 (midpoint)
- Track colour: #F5ECF0 (light blush)
- Active track colour: #4C243B (burgundy)
- Handle colour: #4C243B (burgundy)
- Year displays prominently above the handle
  as user drags — large, bold, #4C243B
- Labels at each end: "2000" and "2024"
- Label colour: #888888

---

### Result Box

**Style:**
- White background
- Thin border: #F5ECF0 (very subtle)
- Generous padding — breathing room
- Centred content
- No shadow

**Content:**
- Small label above number:
  "estimated lifetime earnings lost"
  Colour: #888888, small font

- The number — typewriter effect:
  - Each digit appears one by one with a pause
  - Pause between digits: 150 milliseconds
  - Feels like being typed in real time
  - Font size: very large — dominant
  - Font weight: bold
  - Colour: #4C243B (deep plum)
  - Dollar sign appears first, then digits left to right
  - Example: $ → $2 → $24 → $247 → $247, → $247,0 → $247,000

- Small text below number:
  "compared to a peer who started in a college-level role"
  Colour: #888888, small font

- Typewriter triggers every time:
  - User selects a new major
  - User moves the graduation year slider
  - Number always rewrites itself from scratch

---

### Mini Trajectory Chart

**Position:** directly to the right of the result box
**Size:** compact — same height as result box

**Chart type:** small line chart — two lines

**Updates:** in real time as user changes major or year
- No animation on update — instant redraw
- Only the full initial load uses the slow animation

**Line A — Correctly Employed peer:**
- Colour: #4C243B (deep plum)
- Thin line — 1.5px

**Line B — User's underemployed trajectory:**
- Colour: #1A2A4C (deep slate navy)
- Thin line — 1.5px

**Axes:**
- X: Years 0 to 20 — no label needed
- Y: Cumulative earnings — no label needed
- No gridlines
- Minimal tick marks

**Single annotation:**
- At year 20 show the gap amount
- Small text, #888888
- Updates in real time with the result box

**Hover:**
- Disabled on the mini chart — keep it clean
- Full hover is available on Panel 2's large chart

---

### Data Source
`data/career_trajectories_by_major.csv`
Columns:
- Major
- Field
- Graduation_Year
- Starting_Salary_Employed
- Starting_Salary_Underemployed
- Cumulative_Loss_5yr
- Cumulative_Loss_10yr
- Cumulative_Loss_20yr

This CSV is generated by the Data Analyst agent
using NY Fed underemployment rates by major and
BLS median wages by occupation.

---

### Methodology Note
Small text below the calculator — always visible:
"Estimates based on NY Fed College Labor Market Data
and BLS Occupational Employment Statistics median wages.
Individual outcomes vary. This calculator models the
statistical average for each major — not a guarantee."
Colour: #AAAAAA — very muted, honest, transparent

---

### What This Panel Proves
Panels 1 and 2 show what happened to millions of people.
Panel 3 makes it personal. The typewriter effect forces
the user to watch their number being written — building
tension digit by digit until the full loss lands.
The mini chart updating in real time makes the abstract
concrete — this is YOUR trajectory vs YOUR peer.
This is the most emotionally personal moment
in the entire dashboard.

---

### Tester Checklist — Panel 3
- [ ] Dropdown groups display correctly with field headers
- [ ] All majors appear under correct field group
- [ ] Slider moves smoothly from 2000 to 2024
- [ ] Year displays above handle as user drags
- [ ] Result number updates on every major/year change
- [ ] Typewriter effect plays from scratch on every update
- [ ] Dollar sign appears before digits
- [ ] Pause between digits is 150ms — feels deliberate
- [ ] Mini chart updates instantly on input change
- [ ] Mini chart shows two lines in correct colours
- [ ] Gap annotation updates at year 20 on mini chart
- [ ] Methodology note visible below calculator
- [ ] White background on result box
- [ ] Number colour is #4C243B
- [ ] All inputs have burgundy active states

---

## Panels 4 through 6
Instructions to be found in the data_visualiser2.md file