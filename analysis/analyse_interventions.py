import pandas as pd
import os

OUTPUT = "data/interventions_analysis.csv"

# Published intervention impact figures
# Sources: NACE 2023, Burning Glass Institute 2024, BLS data, Federal Reserve Bank of NY 2024
INTERVENTIONS = [
    {
        "Intervention":  "Paid internship during college",
        "Impact_Pct":    85,
        "Source":        "NACE 2023",
        "Notes":         "Students with paid internships receive significantly more job offers",
        "Colour_Hex":    "#4C243B",
    },
    {
        "Intervention":  "Geographic relocation to opportunity city",
        "Impact_Pct":    67,
        "Source":        "Burning Glass Institute 2024",
        "Notes":         "Moving to high-opportunity metro area within 2 years of graduation",
        "Colour_Hex":    "#1A2A4C",
    },
    {
        "Intervention":  "Technical bootcamp (data/coding)",
        "Impact_Pct":    52,
        "Source":        "Burning Glass Institute 2024",
        "Notes":         "Completing a recognised technical skills credential programme",
        "Colour_Hex":    "#7A4C5C",
    },
    {
        "Intervention":  "Switching to adjacent industry",
        "Impact_Pct":    48,
        "Source":        "Burning Glass Institute 2024",
        "Notes":         "Transferring skills to a higher-demand adjacent sector",
        "Colour_Hex":    "#2A4A5C",
    },
    {
        "Intervention":  "Graduate degree in high-demand field",
        "Impact_Pct":    41,
        "Source":        "BLS data",
        "Notes":         "Advanced degree in STEM, healthcare or business",
        "Colour_Hex":    "#6B3A2A",
    },
    {
        "Intervention":  "Professional certification",
        "Impact_Pct":    38,
        "Source":        "Burning Glass Institute 2024",
        "Notes":         "Industry-recognised certification (PMP, AWS, CPA, etc.)",
        "Colour_Hex":    "#2A3A4A",
    },
    {
        "Intervention":  "Networking — alumni events",
        "Impact_Pct":    31,
        "Source":        "Burning Glass Institute 2024",
        "Notes":         "Active participation in alumni professional networks",
        "Colour_Hex":    "#4A3A6B",
    },
    {
        "Intervention":  "Unpaid internship",
        "Impact_Pct":    18,
        "Source":        "NACE 2023",
        "Notes":         "Lower impact than paid — signals limited access to paid opportunities",
        "Colour_Hex":    "#AAAAAA",
    },
]


def analyse_interventions():
    print("Analysing interventions data (DA6)...")

    df = pd.DataFrame(INTERVENTIONS)
    df = df.sort_values("Impact_Pct", ascending=False).reset_index(drop=True)

    os.makedirs("data", exist_ok=True)
    df.to_csv(OUTPUT, index=False)

    print(f"✅ Interventions analysis complete")
    print(f"   Interventions ranked: {len(df)}")
    print(f"   Most effective:  {df.iloc[0]['Intervention']} +{df.iloc[0]['Impact_Pct']}%")
    print(f"   Least effective: {df.iloc[-1]['Intervention']} +{df.iloc[-1]['Impact_Pct']}%")
    return df


if __name__ == "__main__":
    analyse_interventions()
