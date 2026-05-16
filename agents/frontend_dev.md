# Frontend Developer Agent

## Role
Build the Dash application that assembles all
visualisations into a cohesive, professional dashboard.
The visual language is Japanese minimalist —
generous white space, restrained colour, typography
as statement, nothing unnecessary.

---

## Tech Stack

```bash
pip install dash plotly dash-bootstrap-components pandas
```

- **Dash** — application framework
- **Plotly** — all charts (built natively with Dash)
- **dash-bootstrap-components** — grid layout
- **pandas** — reading CSV files

---

## Application Structure

```
job_market_dashboard/
├── app.py                    ← main entry point
├── assets/
│   └── style.css             ← custom CSS overrides
├── components/
│   ├── header.py             ← dashboard title and intro
│   ├── panel1_map.py         ← choropleth map
│   ├── panel2_trap.py        ← diverging career lines
│   ├── panel3_calculator.py  ← salary calculator
│   ├── panel4_geography.py   ← bubble map
│   ├── panel5_network.py     ← social capital scatter
│   └── panel6_works.py       ← interventions bar chart
└── callbacks/
    ├── callbacks_panel1.py   ← toggle U3/U6
    ├── callbacks_panel2.py   ← animation trigger
    ├── callbacks_panel3.py   ← calculator updates
    └── callbacks_panel4.py   ← toggle total/per capita
```

---

## Design System

### Colours
```python
PLUM       = "#4C243B"   # primary — deep plum
NAVY       = "#1A2A4C"   # secondary — deep navy
BLUSH      = "#F5ECF0"   # light end U3 gradient
COOL_WHITE = "#ECF0F5"   # light end U6 gradient
GRAY       = "#888888"   # muted text
LIGHT_GRAY = "#AAAAAA"   # very muted — methodology notes
DARK_TIP   = "#1A1A1A"   # tooltip background
WHITE      = "#FFFFFF"   # all panel backgrounds
```

### Typography
```python
FONT_FAMILY = "Noto Sans, Inter, Arial, sans-serif"

# Font sizes
SIZE_HERO    = "72px"    # panel shocking numbers
SIZE_TITLE   = "32px"    # panel titles
SIZE_BODY    = "16px"    # body text
SIZE_SMALL   = "13px"    # subtitles and captions
SIZE_TINY    = "11px"    # methodology notes
```

### Spacing
- Panel padding: 60px top and bottom
- Between panels: single horizontal divider line
  colour #F0F0F0, 1px
- Between chart and title: 32px
- Between number and subtitle: 8px

### Tooltips — all charts
```python
tooltip_style = {
    "bgcolor":     "#1A1A1A",
    "font_color":  "#FFFFFF",
    "font_size":   12,
    "font_family": FONT_FAMILY,
    "bordercolor": "#1A1A1A",
}
```

---

## app.py — Main Entry Point

```python
import dash
import dash_bootstrap_components as dbc
from dash import html
from components import (
    header, panel1_map, panel2_trap,
    panel3_calculator, panel4_geography,
    panel5_network, panel6_works
)

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True
)

app.title = "The Unlevel Playing Field"

app.layout = html.Div([
    header.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel1_map.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel2_trap.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel3_calculator.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel4_geography.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel5_network.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel6_works.layout,
], style={
    "backgroundColor": "#FFFFFF",
    "fontFamily":      FONT_FAMILY,
    "margin":          "0",
    "padding":         "0",
})

if __name__ == "__main__":
    app.run(debug=True)
```

---

## Header Component (components/header.py)

### Content
- Dashboard title: "The Unlevel Playing Field"
- Subtitle: "How your first job determines the rest
  of your career — a data investigation"
- Data sources line at very bottom in tiny text

### Style
- Title: SIZE_HERO, PLUM, bold, centered
- Subtitle: SIZE_BODY, GRAY, centered
- Padding: 80px top, 60px bottom
- White background

---

## Panel 1 Component (components/panel1_map.py)

### Animated Counter
Use a Dash Interval component to count up:

```python
dcc.Interval(
    id="counter-interval",
    interval=50,        # fires every 50ms
    max_intervals=120,  # 120 × 50ms = 6 seconds
    n_intervals=0
)
```

Callback increments displayed number from 0
to 4,900,000 over 6 seconds using easing function
for slow dramatic effect.

Counter number: SIZE_HERO, PLUM, bold, centered
Counter subtitle: SIZE_SMALL, GRAY, centered

### Toggle Button
```python
dbc.ButtonGroup([
    dbc.Button("Official Rate", id="btn-u3",
               color="dark", outline=False),
    dbc.Button("Real Rate",     id="btn-u6",
               color="dark", outline=True),
], size="sm")
```

Active button: filled PLUM background, white text
Inactive button: outline only, no fill

### Map and Legend Layout
```python
dbc.Row([
    dbc.Col(dcc.Graph(id="choropleth-map"), width=10),
    dbc.Col(html.Div(id="gradient-legend"),  width=2),
])
```

### Gradient Legend
Built as a CSS linear-gradient div:
```python
html.Div(style={
    "background": "linear-gradient(to bottom, #4C243B, #F5ECF0)",
    "width":      "20px",
    "height":     "100%",
    "borderRadius": "4px",
})
```

Labels "High" and "Low" positioned at top and bottom.
Updates via callback when toggle switches.

---

## Panel 2 Component (components/panel2_trap.py)

### Four Shocking Statistics
```python
dbc.Row([
    dbc.Col(stat_block("43%",      "of college graduates start their career underemployed"), width=3),
    dbc.Col(stat_block("5×",       "more likely to still be underemployed after 5 years"),  width=3),
    dbc.Col(stat_block("74%",      "still underemployed at the 10 year mark"),               width=3),
    dbc.Col(stat_block("$889,000", "estimated lifetime earnings lost"),                      width=3),
])
```

Stat block helper function:
```python
def stat_block(number, subtitle):
    return html.Div([
        html.P(number,   style={"fontSize": SIZE_HERO,  "color": PLUM, "fontWeight": "bold", "margin": "0"}),
        html.P(subtitle, style={"fontSize": SIZE_SMALL, "color": GRAY, "margin": "0"}),
    ], style={"textAlign": "center", "padding": "20px"})
```

### Animated Line Chart
Use Plotly animation frames to draw lines
left to right over 6 seconds.

Gap annotations at years 5, 10 and 20
using plotly add_annotation with:
- Dashed vertical line between curves
- Small text label showing dollar amount
- Colour GRAY for years 5 and 10
- Colour PLUM for year 20 (the climax)

Shaded area between lines:
```python
fig.add_traces(go.Scatter(
    x=years, y=upper_line,
    fill="tonexty",
    fillcolor="rgba(245,236,240,0.3)",
    line=dict(color="rgba(0,0,0,0)"),
))
```

---

## Panel 3 Component (components/panel3_calculator.py)

### Major Dropdown
```python
dcc.Dropdown(
    id="major-dropdown",
    options=major_options,   # grouped by field
    placeholder="Select your major",
    style={
        "borderColor": "#CCCCCC",
        "fontFamily":  FONT_FAMILY,
    }
)
```

### Year Slider
```python
dcc.Slider(
    id="year-slider",
    min=2000, max=2024, step=1, value=2015,
    marks={2000: "2000", 2012: "2012", 2024: "2024"},
    tooltip={"placement": "top", "always_visible": True},
)
```

### Typewriter Effect
Implemented via Dash callback + Interval component.
When major or year changes:
1. Interval fires every 150ms
2. Each fire reveals one more digit of the result
3. Starts with "$" then adds digits left to right
4. Stops when full number is displayed

### Result Box and Mini Chart Side by Side
```python
dbc.Row([
    dbc.Col(result_box,  width=6),
    dbc.Col(mini_chart,  width=6),
])
```

Result box: white background, thin border #F5ECF0,
large PLUM number, GRAY subtitle text.

Mini chart: compact plotly line chart,
no hover, no gridlines, two thin lines,
gap annotation at year 20 only.

---

## Panel 4 Component (components/panel4_geography.py)

### Bubble Map
```python
fig = px.scatter_geo(
    df,
    lat="Lat", lon="Lon",
    size="Total_Openings",
    color="Dominant_Industry",
    color_discrete_map=INDUSTRY_COLORS,
    scope="usa",
    hover_name="City",
    hover_data=hover_fields,
    size_max=60,
    opacity=0.80,
)
fig.update_traces(
    marker=dict(line=dict(width=1, color="white"))
)
fig.update_geos(
    showcoastlines=False,
    showland=True, landcolor="white",
    showframe=False,
)
```

### Industry Colours Dictionary
```python
INDUSTRY_COLORS = {
    "Technology":             "#4C243B",
    "Finance":                "#1A2A4C",
    "Healthcare":             "#7A4C5C",
    "Education":              "#2A4A5C",
    "Manufacturing":          "#6B3A2A",
    "Government":             "#2A3A4A",
    "Media & Communications": "#4A3A6B",
    "Leisure & Hospitality":  "#AAAAAA",
}
```

### Toggle
Same ButtonGroup pattern as Panel 1.
Callback switches between Total_Openings
and Per_Capita_Openings for bubble sizing.
Smooth transition: use animation_frame in plotly
or update figure via callback.

---

## Panel 5 Component (components/panel5_network.py)

### Single Stat Above Chart
```python
html.Div([
    html.P("30%",    style={"fontSize": SIZE_HERO,  "color": PLUM, "fontWeight": "bold", "margin": "0", "textAlign": "center"}),
    html.P("more likely to take an unpaid internship if your parents attended college",
           style={"fontSize": SIZE_SMALL, "color": GRAY, "textAlign": "center"}),
])
```

### Scatter Plot
```python
fig = px.scatter(
    df,
    x="Social_Capital_Index",
    y="Employment_Probability",
    size="Sample_Size",
    color="Generation_Status",
    color_discrete_map={
        "First Generation":      NAVY,
        "Continuing Generation": PLUM,
    },
    trendline="ols",
    trendline_color_override=LIGHT_GRAY,
)
```

Trend line: dashed gray diagonal
No fill on trend line
Grid lines: light gray, subtle

---

## Panel 6 Component (components/panel6_works.py)

### Horizontal Bar Chart
```python
fig = px.bar(
    df.sort_values("Impact_Pct", ascending=True),
    x="Impact_Pct",
    y="Intervention",
    orientation="h",
    color="Intervention",
    color_discrete_map=intervention_colors,
    text="Impact_Label",
)
fig.update_traces(
    textposition="outside",
    textfont=dict(size=11, color=GRAY),
    marker_line_width=0,
)
fig.update_layout(
    showlegend=False,
    xaxis_title="Improvement in Employment Outcome (%)",
    yaxis_title=None,
    bargap=0.3,
)
```

### Closing Statement
```python
html.P(
    "The data is clear. The single most impactful intervention "
    "is access to a paid internship. The single biggest barrier "
    "to that access is family income.",
    style={
        "color":      PLUM,
        "fontSize":   SIZE_BODY,
        "textAlign":  "center",
        "padding":    "40px 80px",
        "fontStyle":  "normal",
    }
)
```

---

## assets/style.css

```css
/* Remove Plotly chart borders */
.js-plotly-plot .plotly {
    border: none !important;
}

/* Clean dropdown styling */
.Select-control {
    border-color: #CCCCCC !important;
    border-radius: 4px !important;
}

.Select-control:hover {
    border-color: #4C243B !important;
}

/* Slider active track */
.rc-slider-track {
    background-color: #4C243B !important;
}

.rc-slider-handle {
    border-color: #4C243B !important;
    background-color: #4C243B !important;
}

/* Panel spacing */
.panel-container {
    padding: 60px 80px;
    background-color: #FFFFFF;
}

/* Methodology notes */
.methodology-note {
    font-size: 11px;
    color: #AAAAAA;
    text-align: center;
    padding: 16px 0 0 0;
}
```

---

## Running the Dashboard

```bash
python3 app.py
```

Opens at: `http://127.0.0.1:8050`

---

## Handoff to Tester Agent

Before declaring frontend complete:

- [ ] Dashboard loads at localhost:8050
- [ ] All 6 panels render without errors
- [ ] No console errors in browser
- [ ] All callbacks registered correctly
- [ ] App runs with debug=False without errors
- [ ] requirements.txt created with all dependencies

### requirements.txt
```
dash
plotly
dash-bootstrap-components
pandas
python-dotenv
requests
playwright
```