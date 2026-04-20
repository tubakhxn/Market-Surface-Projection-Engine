# Market Surface Projection Engine

## dev/creator = tubakhxn h2

## Project Overview
This project is a Python-based quantitative research and trading system that visualizes market data as a 3D surface. It allows users to explore financial time series using scientific surface plots under different projection types (orthographic and perspective). The system also generates simple trading signals based on the geometric properties of the surface and provides a modular backtesting framework.

### Features
- Fetches daily adjusted close prices for multiple assets using yfinance
- Computes daily log returns and constructs a rolling mean/volatility surface
- Visualizes the surface in 3D with orthographic and perspective projections
- Generates trading signals from the surface gradient
- Backtests a simple long/short strategy
- Modular code structure for easy extension

## How to Fork and Run
1. **Fork this repository** using the GitHub interface (click the "Fork" button at the top right of the repo page).
2. **Clone your fork** to your local machine:
   ```bash
   git clone https://github.com/YOUR_USERNAME/Market-Surface-Projection-Engine.git
   cd Market-Surface-Projection-Engine
   ```
3. **Install dependencies** (Python 3.8+ recommended):
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the main script:**
   ```bash
   python -m src.main
   ```

## Relevant Wikipedia Links
- [Quantitative analysis (finance)](https://en.wikipedia.org/wiki/Quantitative_analysis_(finance))
- [Surface plot](https://en.wikipedia.org/wiki/Surface_plot)
- [Backtesting](https://en.wikipedia.org/wiki/Backtesting)
- [Perspective (graphical)](https://en.wikipedia.org/wiki/Perspective_(graphical))
- [Orthographic projection](https://en.wikipedia.org/wiki/Orthographic_projection)
- [Logarithmic return](https://en.wikipedia.org/wiki/Rate_of_return#Logarithmic_or_continuously_compounded_return)

## Directory Structure
- `src/data.py` — Data fetching and preprocessing
- `src/surface.py` — Surface construction
- `src/signals.py` — Trading signal logic
- `src/backtest.py` — Backtesting and performance
- `src/visualize.py` — Visualization routines
- `src/main.py` — Main execution script

---
For questions or contributions, please fork and submit a pull request.
