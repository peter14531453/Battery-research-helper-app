# Battery Research Helper: C-rate Current Calculator

A small Streamlit tool for battery researchers that turns cathode parameters into the charge/discharge currents you need to program on a battery cycler. Pick a cathode material, enter the mass loading and electrode size, and get the areal capacity, total capacity and a full C-rate current table in one step.

## Features

- **Cathode material library** with typical practical specific capacities:

  | Material | Specific capacity (mAh/g) |
  | --- | --- |
  | LFP (LiFePO₄) | 170 |
  | NMC 111 | 160 |
  | NMC 622 | 180 |
  | NMC 811 | 200 |
  | LCO (LiCoO₂) | 140 |
  | NCA | 200 |
  | Sulfur (Li-S) | 1675 |
  | Custom | any value you enter |

- **Two ways to enter mass:** mass loading (mg/cm²) or total active mass (mg). The app converts between them automatically.
- **Two ways to enter electrode size:** area directly (cm²), or the radius of a circular electrode (the default 0.564 cm radius gives a 1 cm² disc).
- **Capacity summary:** areal capacity (mAh/cm²) and total capacity (mAh).
- **C-rate table** for 0.1C, 0.2C, 0.5C, 1C, 2C, 5C, 10C and 20C, showing discharge time, current density and total current.
- **Custom C-rate** calculator for any rate from 0.001C to 1000C.
- **Unit toggle** between mA, mA/cm² and A, A/cm².
- **Nine colour themes** (Light, Dark, Ocean Blue, Forest Green, Deep Purple, Sunset Yellow, Soft Yellow, Hot Pink, Soft Pink).
- Results are shown to four significant figures.

## How the numbers are calculated

```
areal capacity (mAh/cm²) = mass loading (mg/cm²) × specific capacity (mAh/g) / 1000
total capacity (mAh)     = areal capacity × electrode area (cm²)

for a C-rate of n:
  discharge time (h)        = 1 / n
  current density (mA/cm²)  = n × areal capacity
  total current (mA)        = current density × electrode area
```

When you enter total active mass instead of mass loading, the loading is calculated as `total mass / electrode area`. For a circular electrode, `area = π × radius²`.

**Example:** NMC 811 at 2 mg/cm² on a 1 cm² electrode gives 0.4 mAh/cm² and 0.4 mAh in total, so 1C is 0.4 mA and 0.1C is 0.04 mA.

## Getting started

Requires Python 3.9 or newer.

```bash
git clone https://github.com/peter14531453/Battery-research-helper-app.git
cd Battery-research-helper-app
pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens the app in your browser at <http://localhost:8501>.

### Deploy online

The app is a single file with one dependency, so it can be deployed for free on [Streamlit Community Cloud](https://streamlit.io/cloud): connect this repository and set the main file to `app.py`.

## Customising

Everything lives in `app.py`:

- Add or change materials in `CATHODE_MATERIALS` (name → mAh/g).
- Change the rates in the table by editing `C_RATES`.
- Add a colour theme by adding an entry to `THEMES`.

## Notes

The built-in specific capacities are typical practical values meant as a starting point. For accurate cycling currents, use the **Custom** option with the capacity you have measured for your own material.

## Tech stack

Python · [Streamlit](https://streamlit.io)
