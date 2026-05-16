# Data Visualiser Agent — Part 2
## Panels 4, 5, and 6

This file continues from data_visualiser.md which covers Panels 1, 2 and 3.
All design principles, colour palettes and typography rules defined in
data_visualiser.md apply equally here.

---

## Industry Colour Palette
Used exclusively for Panel 4 bubble map.
All colours are deep and muted — no bright or saturated tones.

| Industry               | Colour Name      | Hex     |
|------------------------|------------------|---------|
| Technology             | Deep plum        | #4C243B |
| Finance                | Deep navy        | #1A2A4C |
| Healthcare             | Muted rose       | #7A4C5C |
| Education              | Slate teal       | #2A4A5C |
| Manufacturing          | Warm sienna      | #6B3A2A |
| Government             | Dark steel blue  | #2A3A4A |
| Media & Communications | Deep violet      | #4A3A6B |
| Leisure & Hospitality  | Light gray       | #AAAAAA |

---

## Panel 4 — The Geography

### Title
"Where Are the Jobs Actually Being Created?"

### Subtitle
Small muted text below title:
"Bubble size = job openings · Colour = dominant industry
· Hover for city breakdown"
Colour: #888888

### Purpose
Panel 1 showed WHERE people are struggling.
Panel 4 shows WHERE the opportunities are.
The geographic mismatch between the two maps
is the silent argument — people are struggling
in places where the jobs are not.

---

### Layout
```
[ title                                              ]
[ subtitle                                           ]
[                                                    ]
[ bubble map — 80% width        ] [ legend — 20%   ]
[                                ] [                ]
[ city bubbles sized and         ] [ ⭕ Technology  ]
[ coloured by industry           ] [ ⭕ Finance     ]
[                                ] [ ⭕ Healthcare  ]
[                                ] [ ⭕ Education   ]
[                                ] [ ⭕ Mfg         ]
[                                ] [ ⭕ Government  ]
[                                ] [ ⭕ Media       ]
[                                ] [ ⭕ Leisure     ]
[                                ]                  ]
[ Total Openings | Per Capita    ]                  ]
```

---

### Bubble Map

**Library:** plotly scatter_geo or scatter_mapbox
**Scope:** USA only
**Background:** white — clean, minimal
**No state borders** — same as Panel 1
**No city name labels on map** — hover only

**Each bubble represents one city:**
- Position: city latitude and longitude
- Size: proportional to job openings count
  - Minimum bubble size: 8px (smallest cities)
  - Maximum bubble size: 60px (largest metros)
- Colour: dominant industry in that city
  using the industry colour palette above
- Opacity: 0.80 — slight transparency so
  overlapping bubbles remain visible
- Border: thin white line 1px around each bubble
  for separation when bubbles overlap

**Cities to include:**
All US metro areas with population over 250,000
Approximately 50-60 cities total

---

### Toggle Button

**Position:** below the map, left aligned
**Options:** "Total Openings" | "Per Capita"
**Style:** identical to Panel 1 toggle
- Active: filled #4C243B background, white text
- Inactive: outline only, no fill

**Total Openings mode:**
- Bubble size = raw number of job openings
- Large cities naturally dominate (NYC, LA, Chicago)
- Tooltip shows: "Total openings: 45,230"

**Per Capita mode:**
- Bubble size = job openings per 100,000 residents
- Smaller cities with dense opportunity become visible
- Some mid-size cities will surprisingly grow
- Some large cities will surprisingly shrink
- Tooltip shows: "Per capita: 892 per 100,000 residents"
- This is the more honest and analytically meaningful view

**Transition between modes:**
- Smooth animation as bubbles resize
- Duration: 0.8 seconds
- Easing: ease-in-out

---

### Legend

**Position:** right side of map — vertical
**Style:** minimal, clean

Each industry shown as:
- Filled circle in industry colour
- Industry name in small clean text
- No borders, no background box

Order from top to bottom:
1. Technology #4C243B
2. Finance #1A2A4C
3. Healthcare #7A4C5C
4. Education #2A4A5C
5. Manufacturing #6B3A2A
6. Government #2A3A4A
7. Media & Communications #4A3A6B
8. Leisure & Hospitality #AAAAAA

---

### Hover Tooltip

Triggered on hover over any city bubble.
Style: dark background #1A1A1A, white text,
minimal padding, small clean font.

Content:
```
City Name, State

Total openings:   [number]
Per capita:       [number] per 100,000

Top industries:
1. [Industry]     [%]
2. [Industry]     [%]
3. [Industry]     [%]
4. [Industry]     [%]
5. [Industry]     [%]
```

Both total openings AND per capita always shown
regardless of which toggle is active —
the user should always see both numbers.

---

### Data Sources
- `data/bls_metro_job_openings.csv`
  Columns: City, State, Lat, Lon, Total_Openings,
  Population, Per_Capita_Openings, Dominant_Industry,
  Tech_Pct, Finance_Pct, Health_Pct, Education_Pct,
  Manufacturing_Pct, Government_Pct, Media_Pct, Leisure_Pct

Sources used to build this CSV:
- BLS LAUS API — metro area employment data ✅
- USAJobs API — federal openings by city ✅
- Census Bureau population by metro area ✅

---

### What This Panel Proves
The per capita toggle is the most analytically
honest moment in the dashboard. When the user
switches to per capita, some unexpected cities
emerge as opportunity-rich — and some assumed
powerhouses shrink. This is the data telling
the user where to actually look for work,
not where everyone assumes the jobs are.

---

### Tester Checklist — Panel 4
- [ ] All ~50-60 cities render as bubbles
- [ ] No city name labels visible on map
- [ ] Bubble colours match industry palette exactly
- [ ] Toggle switches between total and per capita
- [ ] Bubble sizes update smoothly on toggle
- [ ] Transition animation takes 0.8 seconds
- [ ] Hover tooltip shows all required fields
- [ ] Both total and per capita shown in tooltip
  regardless of active toggle
- [ ] Legend shows all 8 industries correctly
- [ ] White background renders correctly
- [ ] No state borders visible

---

## Panel 5 — The Network Gap

### Title
"The Invisible Variable"

### Subtitle
"Social capital — who you know — predicts career outcomes
more reliably than GPA, major or university prestige."
Colour: #888888

### Purpose
Panels 1 through 4 showed WHAT is happening and WHERE.
Panel 5 explains WHY. The answer is social capital —
access to networks, mentors and opportunities that
correlate directly with family income and background.
This is the most intellectually challenging panel
and the most important for policy implications.

---

### Layout
```
[ title                                              ]
[ subtitle                                           ]
[                                                    ]
[ shocking stat — centred                            ]
[                                                    ]
[ scatter plot — full width                          ]
[                                                    ]
[ methodology note                                   ]
```

---

### Single Shocking Stat Above Chart

Displayed centred above the scatter plot:

Number: 30%
Subtitle: "more likely to take an unpaid internship
if your parents attended college —
the hidden door to professional networks"
Number colour: #4C243B
Number size: very large, bold
Subtitle: small, #888888

---

### Scatter Plot

**Chart type:** scatter plot

**X axis:**
- Label: "Social Capital Index (0 = lowest access · 100 = highest)"
- Range: 0 to 100
- Tick marks at 0, 25, 50, 75, 100
- Light gray gridlines

**Y axis:**
- Label: "Probability of Starting in College-Level Job (%)"
- Range: 0 to 100
- Tick marks at 0, 25, 50, 75, 100
- Light gray gridlines

**Each dot = one demographic group:**
- Size of dot = number of people in that group
- Colour = demographic category:
  - First generation graduates: #1A2A4C (navy)
  - Continuing generation graduates: #4C243B (plum)
  - By race/ethnicity subcategories: shades between

**Trend line:**
- Single diagonal line of best fit
- Colour: #AAAAAA (light gray)
- Dashed: yes
- No fill — clean

**The story the chart tells:**
Near-perfect diagonal correlation —
the higher the social capital score
the higher the probability of starting correctly employed.
The dots cluster tightly around the line.
This IS the argument.

**Hover tooltip:**
```
[Demographic Group]

Social Capital Index:  [score]
Employment probability: [%]
Sample size:           [n]

Key factors:
· Parental education:  [%] college educated
· Internship access:   [%] had paid internship
· Metro opportunity:   [score]
```

---

### Social Capital Index — Methodology

The Social Capital Index is a composite measure.
It is NOT a single published formula.
It is constructed transparently from four
independently published data sources:

Component 1 — Internship access (30% weight)
Source: NACE 2023, Internexxus 2024

Component 2 — First generation penalty (25% weight)
Source: Science Publishing Group 2025

Component 3 — Geographic opportunity (25% weight)
Source: BLS LAUS metro employment data

Component 4 — Parental education network (20% weight)
Source: Census Bureau educational attainment data

Theoretical framework: Bourdieu, P. (1986)
"The Forms of Capital"

---

### Methodology Note
Always visible below the chart in small muted text:
"The Social Capital Index is a composite measure
constructed from four independently published sources.
Weights reflect editorial judgement informed by
published research — not a single published formula.
Full methodology available on request.
Theoretical framework: Bourdieu (1986)."
Colour: #AAAAAA

---

### Data Source
`data/social_capital_analysis.csv`
Columns: Demographic_Group, Social_Capital_Index,
Employment_Probability, Sample_Size,
Parental_Education_Pct, Internship_Access_Pct,
Metro_Opportunity_Score, Generation_Status

Generated by the Data Analyst agent using
Census API, NY Fed data and published research.

---

### What This Panel Proves
The near-perfect diagonal line is the most
intellectually powerful image in the dashboard.
It shows that employment outcomes are not random —
they are systematically predicted by access.
This transforms the dashboard from describing
a problem to explaining its root cause.

---

### Tester Checklist — Panel 5
- [ ] Shocking stat displays correctly above chart
- [ ] Scatter plot renders all demographic groups
- [ ] Dot sizes reflect sample sizes correctly
- [ ] Trend line renders as dashed gray diagonal
- [ ] Hover tooltip shows all required fields
- [ ] X and Y axes labelled correctly
- [ ] Methodology note visible below chart
- [ ] White background on all elements

---

## Panel 6 — What Actually Works

### Title
"The Evidence — What Actually Changes Outcomes"

### Subtitle
"Not all paths out of underemployment are equal.
Here is what the data says actually works."
Colour: #888888

### Purpose
The dashboard has shown the problem (Panels 1-2),
made it personal (Panel 3), shown the geography (Panel 4)
and explained the root cause (Panel 5).
Panel 6 is the answer — what interventions
actually move the needle on underemployment outcomes.
This is the most hopeful panel. It ends the dashboard
on agency rather than despair.

---

### Layout
```
[ title                                              ]
[ subtitle                                           ]
[                                                    ]
[ horizontal bar chart — full width                  ]
[                                                    ]
[ each bar = one intervention                        ]
[ bar length = % improvement in employment outcome   ]
[                                                    ]
[ methodology note                                   ]
```

---

### Horizontal Bar Chart

**Chart type:** horizontal bar chart
**Orientation:** bars extend left to right
**Sort order:** longest bar at top — most effective first
**Background:** white

**Interventions and their published impact:**

| Intervention | Impact | Colour |
|---|---|---|
| Paid internship during college | +85% hiring probability | #4C243B |
| Geographic relocation to opportunity city | +67% | #1A2A4C |
| Technical bootcamp (data/coding) | +52% | #7A4C5C |
| Switching to adjacent industry | +48% | #2A4A5C |
| Graduate degree in high-demand field | +41% | #6B3A2A |
| Professional certification | +38% | #2A3A4A |
| Networking — alumni events | +31% | #4A3A6B |
| Unpaid internship | +18% | #AAAAAA |

**Bar styling:**
- Bar height: comfortable — not too thin, not too thick
- Bar colour: each intervention gets its own colour
  from the industry palette — consistent, harmonious
- Bar end: rounded corners — clean, modern
- Value label at end of each bar: "+85%" in small text
  Colour: #888888

**Y axis (intervention names):**
- Left aligned
- Clean font, medium size
- Colour: #333333

**X axis:**
- Label: "Improvement in Employment Outcome (%)"
- Range: 0 to 100
- Light gray gridlines

**Hover tooltip:**
```
[Intervention name]

Improvement: +[%]
Source: [published source]
Sample size: [n]
Notes: [one line context]
```

---

### Closing Statement
Below the chart — centred — slightly larger than
the methodology note but still restrained:

"The data is clear. The single most impactful
intervention is access to a paid internship.
The single biggest barrier to that access
is family income."

Text colour: #4C243B
Font: medium, not bold — let the words land quietly

This is the last thing the user reads.
It brings the entire dashboard full circle —
from the 4.9 million counter in Panel 1
back to the root cause Panel 5 identified
and now to the solution Panel 6 reveals.
One sentence. The whole argument. 🎯

---

### Data Sources
`data/interventions_analysis.csv`
Columns: Intervention, Impact_Pct, Source,
Sample_Size, Notes, Colour_Hex

Sources:
- NACE internship impact research
- Burning Glass Institute career mobility data
- Scraped via Playwright from public research pages

---

### Methodology Note
"Impact figures represent published research findings
on average employment outcome improvements.
Individual results vary significantly.
Sources: NACE 2023, Burning Glass Institute 2024,
Federal Reserve Bank of New York 2024."
Colour: #AAAAAA

---

### Tester Checklist — Panel 6
- [ ] Bars sorted longest to shortest correctly
- [ ] Each bar uses correct colour from palette
- [ ] Value labels display at end of each bar
- [ ] Hover tooltip shows source and sample size
- [ ] Closing statement displays below chart
- [ ] Closing statement colour is #4C243B
- [ ] Methodology note visible below closing statement
- [ ] White background on all elements
- [ ] X axis label displays correctly
- [ ] Bars have rounded corners