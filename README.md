# FRC DataViz - REBUILT 2026

A comprehensive Streamlit dashboard for analyzing FRC (FIRST Robotics Competition) match data for the 2026 game **REBUILT**.

## Features

- 📊 **Team Performance Metrics**: Calculate OPR, average points, consistency, win rates, fuel efficiency, and more
- ⛽ **Fuel Scoring Analysis**: Track fuel scored in auto vs teleop, hub active vs inactive states
- 🔄 **Cycle Efficiency**: Analyze fuel per cycle and throughput metrics
- 🏗️ **Endgame Climb Analysis**: Track climb state distribution (None/Low/Mid/High)
- 🚀 **Mobility Tracking**: Monitor autonomous mobility success rates
- 📈 **Interactive Visualizations**: Multiple chart types including bar charts, box plots, scatter plots, and radar charts
- 🔍 **Team Comparison**: Compare multiple teams side-by-side with normalized metrics
- 📉 **Trend Analysis**: Track team performance over time
- 📋 **Statistical Analysis**: Mean, median, standard deviation, and other statistical measures
- 🔌 **Plug-and-Play**: Simply upload your CSV file and start analyzing

## Installation

1. Install Python 3.8 or higher
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Upload your CSV file with FRC match data
3. Explore the various tabs for different analyses

## CSV Format

Your CSV file should include the following columns (column names are case-insensitive and flexible):

### Required Columns:
- `team_number` or `team_id` - Team number
- `match_number` or `match_id` - Match identifier
- `total_points` - Total points scored in the match (or will be calculated)

### Recommended Columns:
- `event_name` - Name of the event
- `match_type` - Type of match (qualifier/elimination)
- `alliance_color` - Alliance color (red/blue)
- `fuel_scored_auto` - Fuel scored during autonomous period
- `fuel_scored_teleop_active` - Fuel scored during teleop when hub is active
- `fuel_scored_teleop_inactive` - Fuel scored during teleop when hub is inactive
- `fuel_attempts` - Total fuel scoring attempts
- `mobility` - Whether robot left starting area in auto (True/False)
- `endgame_climb_state` - Climb state achieved (None/Low/Mid/High)
- `total_cycles` - Number of scoring cycles completed
- `penalties` - Number of penalties
- `win_loss_tie` - Match result (1=win, 0=tie, -1=loss)

## Metrics Calculated

- **OPR (Offensive Power Rating)**: Estimated offensive contribution of each team
- **Average Points**: Mean points per match
- **Consistency**: Inverse of standard deviation (higher = more consistent)
- **Fuel Efficiency**: Percentage of fuel attempts that were successful
- **Average Fuel Scored**: Mean fuel scored per match (auto + teleop)
- **Hub Active Percentage**: Percentage of teleop fuel scored when hub is active
- **Cycle Efficiency**: Fuel scored per cycle
- **Mobility Success Rate**: Percentage of matches with successful mobility
- **Climb Success Rate**: Percentage of matches with any climb (Low/Mid/High)
- **Climb State Distribution**: Breakdown of None/Low/Mid/High climb rates
- **Win Rate**: Percentage of matches won
- **Fuel per Match**: Average fuel scored per match

## Example CSV

See the app's upload page for an example CSV template that you can download and use as a starting point.

## Notes

- Column names are automatically normalized (case-insensitive)
- The app handles various column name variations
- OPR calculation requires alliance score data (will attempt to calculate from individual team scores if not provided)
