import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from scipy import stats
from sklearn.linear_model import LinearRegression
from PIL import Image
import os
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="MORT 11 - FRC DataViz | REBUILT 2026",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Team logo configuration - Update this path to your logo file
# Place your MORT 11 logo file in the same directory as this app.py file
# Supported formats: .png, .jpg, .jpeg, .svg, .gif
# Recommended size: 200x200px to 400x400px for best display
LOGO_PATH = "mort11_logo.png"  # Change this filename to match your logo file

# Custom CSS for black and yellow theme
st.markdown("""
    <style>
    /* Main theme colors */
    :root {
        --primary-yellow: #FFD700;
        --dark-yellow: #FFA500;
        --black: #000000;
        --dark-gray: #1a1a1a;
        --medium-gray: #2d2d2d;
        --light-gray: #404040;
    }
    
    /* Main app background */
    .stApp {
        background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
    }
    
    /* Header styling */
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #FFD700 0%, #FFA500 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 1rem;
        padding: 1rem;
        text-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
    }
    
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #1a1a1a;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a1a 0%, #000000 100%);
        border-right: 3px solid #FFD700;
    }
    
    [data-testid="stSidebar"] .css-1d391kg {
        background: transparent;
    }
    
    /* Sidebar headers */
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #FFD700 !important;
        border-bottom: 2px solid #FFD700;
        padding-bottom: 0.5rem;
    }
    
    /* Main content area */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Headers in main content */
    h1, h2, h3 {
        color: #FFD700 !important;
    }
    
    /* Metric cards */
    [data-testid="stMetricValue"] {
        color: #FFD700 !important;
        font-size: 2rem;
    }
    
    [data-testid="stMetricLabel"] {
        color: #FFA500 !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #FFD700 0%, #FFA500 100%);
        color: #000000;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 4px 10px rgba(255, 215, 0, 0.3);
    }
    
    .stButton > button:hover {
        background: linear-gradient(90deg, #FFA500 0%, #FFD700 100%);
        box-shadow: 0 6px 15px rgba(255, 215, 0, 0.5);
        transform: translateY(-2px);
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        background-color: #2d2d2d;
        border: 2px dashed #FFD700;
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Select boxes and inputs */
    .stSelectbox > div > div {
        background-color: #2d2d2d;
        color: #FFD700;
        border: 1px solid #FFD700;
    }
    
    .stTextInput > div > div > input {
        background-color: #2d2d2d;
        color: #FFD700;
        border: 1px solid #FFD700;
    }
    
    /* Dataframes */
    .dataframe {
        background-color: #1a1a1a;
        color: #FFD700;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #1a1a1a;
        border-bottom: 2px solid #FFD700;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #FFA500;
    }
    
    .stTabs [aria-selected="true"] {
        color: #FFD700 !important;
        border-bottom: 3px solid #FFD700;
    }
    
    /* Info boxes */
    .stInfo {
        background-color: #2d2d2d;
        border-left: 4px solid #FFD700;
        color: #FFD700;
    }
    
    .stWarning {
        background-color: #2d2d2d;
        border-left: 4px solid #FFA500;
        color: #FFA500;
    }
    
    /* Radio buttons */
    .stRadio > label {
        color: #FFD700 !important;
    }
    
    /* Multiselect */
    .stMultiSelect > div > div {
        background-color: #2d2d2d;
        color: #FFD700;
        border: 1px solid #FFD700;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #FFD700, transparent);
        margin: 2rem 0;
    }
    
    /* Plotly chart containers */
    .js-plotly-plot {
        background-color: #1a1a1a !important;
    }
    
    /* Success messages */
    .stSuccess {
        background-color: #2d2d2d;
        border-left: 4px solid #FFD700;
        color: #FFD700;
    }
    
    /* Error messages */
    .stError {
        background-color: #2d2d2d;
        border-left: 4px solid #ff4444;
        color: #ff6666;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #FFD700 !important;
    }
    
    /* Markdown text */
    .stMarkdown {
        color: #e0e0e0;
    }
    
    /* Code blocks */
    .stCodeBlock {
        background-color: #1a1a1a;
        border: 1px solid #FFD700;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #2d2d2d;
        color: #FFD700;
        border: 1px solid #FFD700;
    }
    
    /* Number input */
    .stNumberInput > div > div > input {
        background-color: #2d2d2d;
        color: #FFD700;
        border: 1px solid #FFD700;
    }
    </style>
""", unsafe_allow_html=True)

# Header with MORT 11 logo
header_col1, header_col2 = st.columns([3, 1])
with header_col1:
    st.markdown('<h1 class="main-header">🤖 MORT 11 - FRC DataViz | REBUILT 2026</h1>', unsafe_allow_html=True)
with header_col2:
    # Logo image container - displays team logo if file exists
    if os.path.exists(LOGO_PATH):
        try:
            logo_img = Image.open(LOGO_PATH)
            # Resize logo to fit nicely (max width 150px, maintain aspect ratio)
            logo_img.thumbnail((150, 150), Image.Resampling.LANCZOS)
            st.image(logo_img, use_container_width=False, width=120)
        except Exception as e:
            # Fallback if image can't be loaded
            st.markdown("""
                <div style="
                    background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
                    padding: 20px;
                    border-radius: 15px;
                    box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
                    border: 2px solid #FFD700;
                    text-align: center;
                    margin-top: 10px;
                ">
                    <p style="font-size: 1.8rem; font-weight: bold; color: #000000; margin: 0;">MORT 11</p>
                    <p style="font-size: 0.9rem; color: #000000; margin: 5px 0 0 0; opacity: 0.8;">REBUILT 2026</p>
                </div>
            """, unsafe_allow_html=True)
    else:
        # Placeholder if logo file doesn't exist
        st.markdown("""
            <div style="
                background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
                padding: 20px;
                border-radius: 15px;
                box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
                border: 2px solid #FFD700;
                text-align: center;
                margin-top: 10px;
            ">
                <p style="font-size: 1.8rem; font-weight: bold; color: #000000; margin: 0;">MORT 11</p>
                <p style="font-size: 0.9rem; color: #000000; margin: 5px 0 0 0; opacity: 0.8;">REBUILT 2026</p>
                <p style="font-size: 0.7rem; color: #000000; margin: 5px 0 0 0; opacity: 0.6;">Add logo: mort11_logo.png</p>
            </div>
        """, unsafe_allow_html=True)

# Sidebar for file upload and filters
with st.sidebar:
    st.markdown("""
        <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%); border-radius: 10px; margin-bottom: 2rem;">
            <h2 style="color: #000000; margin: 0;">⚡ MORT 11</h2>
            <p style="color: #000000; margin: 5px 0 0 0; font-size: 0.9rem; opacity: 0.8;">REBUILT 2026</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.header("📊 Data Upload")
    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=['csv'],
        help="Upload your FRC match data CSV file"
    )
    
    st.markdown("---")
    st.header("📋 CSV Format Guide")
    st.markdown("""
    Your CSV should include columns like:
    - `team_number` or `team_id`
    - `match_number` or `match_id`
    - `event_name`
    - `match_type` (qualifier/elimination)
    - `alliance_color` (red/blue)
    - `fuel_scored_auto` (fuel scored in autonomous)
    - `fuel_scored_teleop_active` (fuel scored when hub is active)
    - `fuel_scored_teleop_inactive` (fuel scored when hub is inactive)
    - `fuel_attempts` (total fuel scoring attempts)
    - `mobility` (True/False - left starting area in auto)
    - `endgame_climb_state` (None/Low/Mid/High)
    - `total_cycles` (number of scoring cycles)
    - `total_points` (calculated or provided)
    - `penalties`
    - `win_loss_tie` (1=win, 0=tie, -1=loss)
    """)

# Initialize session state
if 'df' not in st.session_state:
    st.session_state.df = None
if 'metrics_df' not in st.session_state:
    st.session_state.metrics_df = None

def calculate_opr(df):
    """Calculate Offensive Power Rating (OPR) for each team"""
    if df is None or df.empty:
        return pd.DataFrame()
    
    # Try to find team and alliance columns
    team_col = None
    for col in ['team_id', 'team_number', 'team', 'teamNumber']:
        if col in df.columns:
            team_col = col
            break
    
    if team_col is None:
        return pd.DataFrame()
    
    # Try to find alliance score column
    alliance_score_col = None
    for col in ['alliance_score', 'alliance_total', 'total_alliance_points']:
        if col in df.columns:
            alliance_score_col = col
            break
    
    # If no alliance score, try to sum individual team scores per match
    if alliance_score_col is None:
        match_col = None
        for col in ['match_id', 'match_number', 'match', 'matchNumber']:
            if col in df.columns:
                match_col = col
                break
        
        if match_col and 'total_points' in df.columns:
            alliance_scores = df.groupby([match_col, 'alliance_color'])['total_points'].sum().reset_index()
            alliance_scores.columns = [match_col, 'alliance_color', 'alliance_score']
            df = df.merge(alliance_scores, on=[match_col, 'alliance_color'], how='left')
            alliance_score_col = 'alliance_score'
    
    if alliance_score_col is None:
        return pd.DataFrame()
    
    # Build OPR system
    teams = df[team_col].unique()
    matches = df[match_col].unique() if match_col else df.index
    
    # Create matrix for least squares
    A = []
    b = []
    
    for match in matches:
        match_data = df[df[match_col] == match] if match_col else df.loc[[match]]
        for alliance in match_data['alliance_color'].unique():
            alliance_teams = match_data[match_data['alliance_color'] == alliance][team_col].values
            alliance_score = match_data[match_data['alliance_color'] == alliance][alliance_score_col].iloc[0]
            
            row = np.zeros(len(teams))
            for team in alliance_teams:
                row[np.where(teams == team)[0][0]] = 1
            
            A.append(row)
            b.append(alliance_score)
    
    if len(A) == 0:
        return pd.DataFrame()
    
    A = np.array(A)
    b = np.array(b)
    
    # Solve least squares
    try:
        opr_values = np.linalg.lstsq(A, b, rcond=None)[0]
        opr_df = pd.DataFrame({
            'team': teams,
            'OPR': opr_values
        })
        return opr_df
    except:
        return pd.DataFrame()

def calculate_team_metrics(df):
    """Calculate comprehensive metrics for each team - REBUILT 2026"""
    if df is None or df.empty:
        return pd.DataFrame()
    
    # Find team column
    team_col = None
    for col in ['team_id', 'team_number', 'team', 'teamnumber']:
        if col in df.columns:
            team_col = col
            break
    
    if team_col is None:
        return pd.DataFrame()
    
    metrics = []
    
    for team in df[team_col].unique():
        team_data = df[df[team_col] == team]
        
        metric_row = {'team': team}
        
        # Basic stats
        if 'total_points' in df.columns:
            metric_row['avg_points'] = team_data['total_points'].mean()
            metric_row['median_points'] = team_data['total_points'].median()
            metric_row['std_points'] = team_data['total_points'].std()
            metric_row['max_points'] = team_data['total_points'].max()
            metric_row['min_points'] = team_data['total_points'].min()
            metric_row['consistency'] = 1 / (1 + team_data['total_points'].std()) if team_data['total_points'].std() > 0 else 0
        
        # Fuel scoring metrics
        if 'fuel_scored_auto' in df.columns:
            metric_row['avg_fuel_auto'] = team_data['fuel_scored_auto'].mean()
            metric_row['total_fuel_auto'] = team_data['fuel_scored_auto'].sum()
        
        if 'fuel_scored_teleop_active' in df.columns:
            metric_row['avg_fuel_teleop_active'] = team_data['fuel_scored_teleop_active'].mean()
            metric_row['total_fuel_teleop_active'] = team_data['fuel_scored_teleop_active'].sum()
        
        if 'fuel_scored_teleop_inactive' in df.columns:
            metric_row['avg_fuel_teleop_inactive'] = team_data['fuel_scored_teleop_inactive'].mean()
            metric_row['total_fuel_teleop_inactive'] = team_data['fuel_scored_teleop_inactive'].sum()
        
        # Total fuel scored
        fuel_cols = []
        if 'fuel_scored_auto' in df.columns:
            fuel_cols.append('fuel_scored_auto')
        if 'fuel_scored_teleop_active' in df.columns:
            fuel_cols.append('fuel_scored_teleop_active')
        if 'fuel_scored_teleop_inactive' in df.columns:
            fuel_cols.append('fuel_scored_teleop_inactive')
        
        if fuel_cols:
            metric_row['avg_total_fuel'] = team_data[fuel_cols].sum(axis=1).mean()
            metric_row['total_fuel_scored'] = team_data[fuel_cols].sum(axis=1).sum()
        
        # Fuel efficiency
        if 'fuel_attempts' in df.columns and fuel_cols:
            total_attempts = team_data['fuel_attempts'].sum()
            total_scored = team_data[fuel_cols].sum(axis=1).sum()
            metric_row['fuel_efficiency'] = (total_scored / total_attempts * 100) if total_attempts > 0 else 0
            metric_row['avg_fuel_per_match'] = team_data[fuel_cols].sum(axis=1).mean()
        
        # Hub activity impact
        if 'fuel_scored_teleop_active' in df.columns and 'fuel_scored_teleop_inactive' in df.columns:
            total_active = team_data['fuel_scored_teleop_active'].sum()
            total_inactive = team_data['fuel_scored_teleop_inactive'].sum()
            total_teleop = total_active + total_inactive
            metric_row['hub_active_percentage'] = (total_active / total_teleop * 100) if total_teleop > 0 else 0
        
        # Cycle efficiency
        if 'total_cycles' in df.columns:
            metric_row['avg_cycles_per_match'] = team_data['total_cycles'].mean()
            if fuel_cols:
                total_fuel = team_data[fuel_cols].sum(axis=1).sum()
                total_cycles = team_data['total_cycles'].sum()
                metric_row['fuel_per_cycle'] = (total_fuel / total_cycles) if total_cycles > 0 else 0
        
        # Mobility
        if 'mobility' in df.columns:
            # Handle boolean, string, or numeric values
            if team_data['mobility'].dtype == bool:
                mobility_success = team_data['mobility'].sum()
            else:
                # Convert to string and check for True/true/1
                mobility_str = team_data['mobility'].astype(str).str.lower()
                mobility_success = ((mobility_str == 'true') | (mobility_str == '1') | (mobility_str == 'yes')).sum()
            metric_row['mobility_success_rate'] = (mobility_success / len(team_data) * 100) if len(team_data) > 0 else 0
        
        # Endgame climb metrics
        if 'endgame_climb_state' in df.columns:
            # Normalize climb state values (case-insensitive)
            climb_normalized = team_data['endgame_climb_state'].astype(str).str.strip().str.title()
            climb_states = climb_normalized.value_counts()
            # Handle variations: None, Low, Mid, High
            metric_row['climb_none_rate'] = (climb_states.get('None', 0) / len(team_data) * 100) if len(team_data) > 0 else 0
            metric_row['climb_low_rate'] = (climb_states.get('Low', 0) / len(team_data) * 100) if len(team_data) > 0 else 0
            metric_row['climb_mid_rate'] = (climb_states.get('Mid', 0) / len(team_data) * 100) if len(team_data) > 0 else 0
            metric_row['climb_high_rate'] = (climb_states.get('High', 0) / len(team_data) * 100) if len(team_data) > 0 else 0
            # Overall climb success (any climb)
            climb_success = len(team_data) - climb_states.get('None', 0)
            metric_row['climb_success_rate'] = (climb_success / len(team_data) * 100) if len(team_data) > 0 else 0
        
        # Win/Loss
        if 'win_loss_tie' in df.columns:
            wins = (team_data['win_loss_tie'] == 1).sum()
            losses = (team_data['win_loss_tie'] == -1).sum()
            ties = (team_data['win_loss_tie'] == 0).sum()
            total = len(team_data)
            metric_row['win_rate'] = (wins / total * 100) if total > 0 else 0
            metric_row['wins'] = wins
            metric_row['losses'] = losses
            metric_row['ties'] = ties
        
        # Penalties
        if 'penalties' in df.columns:
            metric_row['avg_penalties'] = team_data['penalties'].mean()
        
        # Match count
        metric_row['matches_played'] = len(team_data)
        
        metrics.append(metric_row)
    
    return pd.DataFrame(metrics)

def load_and_process_data(file):
    """Load CSV and process it"""
    try:
        df = pd.read_csv(file)
        
        # Normalize column names (case-insensitive)
        df.columns = df.columns.str.lower().str.strip()
        
        # Try to standardize common column name variations - REBUILT 2026
        column_mapping = {
            'teamnumber': 'team_number',
            'teamid': 'team_id',
            'matchnumber': 'match_number',
            'matchid': 'match_id',
            'totalpoints': 'total_points',
            'fuelscoredauto': 'fuel_scored_auto',
            'fuelscoredteleopactive': 'fuel_scored_teleop_active',
            'fuelscoredteleopinactive': 'fuel_scored_teleop_inactive',
            'fuelattempts': 'fuel_attempts',
            'totalcycles': 'total_cycles',
            'endgameclimbstate': 'endgame_climb_state',
            'winlosstie': 'win_loss_tie',
            'eventname': 'event_name',
            'matchtype': 'match_type',
            'alliancecolor': 'alliance_color'
        }
        
        for old, new in column_mapping.items():
            if old in df.columns and new not in df.columns:
                df.rename(columns={old: new}, inplace=True)
        
        return df
    except Exception as e:
        st.error(f"Error loading file: {str(e)}")
        return None

# Main app logic
if uploaded_file is not None:
    df = load_and_process_data(uploaded_file)
    
    if df is not None and not df.empty:
        st.session_state.df = df
        
        # Calculate metrics
        with st.spinner("Calculating metrics..."):
            metrics_df = calculate_team_metrics(df)
            opr_df = calculate_opr(df)
            
            if not opr_df.empty:
                metrics_df = metrics_df.merge(opr_df, on='team', how='left')
            
            st.session_state.metrics_df = metrics_df
        
        # Display data overview
        st.header("📈 MORT 11 - Data Overview")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Matches", len(df))
        with col2:
            team_col = None
            for col in ['team_id', 'team_number', 'team', 'teamnumber']:
                if col in df.columns:
                    team_col = col
                    break
            if team_col:
                st.metric("Unique Teams", df[team_col].nunique())
        with col3:
            if 'total_points' in df.columns:
                st.metric("Avg Match Score", f"{df['total_points'].mean():.1f}")
        with col4:
            if 'win_loss_tie' in df.columns:
                wins = (df['win_loss_tie'] == 1).sum()
                st.metric("Total Wins", wins)
        
        st.markdown("---")
        
        # Tabs for different views
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📊 Team Metrics", 
            "📈 Visualizations", 
            "🔍 Team Comparison",
            "📉 Trends & Analysis",
            "📋 Raw Data"
        ])
        
        with tab1:
            st.header("MORT 11 - Team Performance Metrics")
            
            if st.session_state.metrics_df is not None and not st.session_state.metrics_df.empty:
                # Filters
                col1, col2 = st.columns(2)
                with col1:
                    selected_teams = st.multiselect(
                        "Select Teams",
                        options=sorted(st.session_state.metrics_df['team'].unique()),
                        default=sorted(st.session_state.metrics_df['team'].unique())[:10] if len(st.session_state.metrics_df) > 10 else sorted(st.session_state.metrics_df['team'].unique())
                    )
                
                with col2:
                    sort_by = st.selectbox(
                        "Sort By",
                        options=[col for col in st.session_state.metrics_df.columns if col != 'team'],
                        index=0 if 'avg_points' in st.session_state.metrics_df.columns else 0
                    )
                    sort_order = st.radio("Order", ["Descending", "Ascending"], horizontal=True)
                
                # Filter and sort
                filtered_metrics = st.session_state.metrics_df[
                    st.session_state.metrics_df['team'].isin(selected_teams)
                ].copy()
                
                if not filtered_metrics.empty and sort_by in filtered_metrics.columns:
                    filtered_metrics = filtered_metrics.sort_values(
                        by=sort_by,
                        ascending=(sort_order == "Ascending")
                    )
                
                # Display metrics table
                st.dataframe(
                    filtered_metrics,
                    use_container_width=True,
                    hide_index=True
                )
                
                # Download button
                csv = filtered_metrics.to_csv(index=False)
                st.download_button(
                    label="📥 Download Metrics CSV",
                    data=csv,
                    file_name="frc_metrics.csv",
                    mime="text/csv"
                )
        
        with tab2:
            st.header("MORT 11 - Data Visualizations")
            
            if st.session_state.metrics_df is not None and not st.session_state.metrics_df.empty:
                # Visualization options - REBUILT 2026
                viz_type = st.selectbox(
                    "Select Visualization",
                    [
                        "Average Points per Team",
                        "Points Distribution (Box Plot)",
                        "Fuel Scoring Breakdown",
                        "Auto vs Teleop Fuel Contribution",
                        "Hub Active vs Inactive Fuel",
                        "Fuel Efficiency Analysis",
                        "Cycle Efficiency",
                        "Endgame Climb Distribution",
                        "Climb Success Rate",
                        "Mobility Success Rate",
                        "Consistency vs Average Points",
                        "OPR Ranking",
                        "Win Rate Analysis"
                    ]
                )
                
                if viz_type == "Average Points per Team":
                    if 'avg_points' in st.session_state.metrics_df.columns:
                        fig = px.bar(
                            st.session_state.metrics_df.sort_values('avg_points', ascending=False).head(20),
                            x='team',
                            y='avg_points',
                            title="Top 20 Teams by Average Points",
                            labels={'avg_points': 'Average Points', 'team': 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Points Distribution (Box Plot)":
                    if 'total_points' in df.columns and team_col:
                        top_teams = st.session_state.metrics_df.nlargest(15, 'avg_points')['team'].values
                        filtered_df = df[df[team_col].isin(top_teams)]
                        fig = px.box(
                            filtered_df,
                            x=team_col,
                            y='total_points',
                            title="Score Distribution for Top 15 Teams",
                            labels={'total_points': 'Points', team_col: 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Fuel Scoring Breakdown":
                    if 'avg_total_fuel' in st.session_state.metrics_df.columns:
                        top_teams = st.session_state.metrics_df.nlargest(15, 'avg_total_fuel')
                        fig = px.bar(
                            top_teams,
                            x='team',
                            y='avg_total_fuel',
                            title="Top 15 Teams by Average Fuel Scored",
                            labels={'avg_total_fuel': 'Average Fuel Scored', 'team': 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Auto vs Teleop Fuel Contribution":
                    if all(col in st.session_state.metrics_df.columns for col in ['avg_fuel_auto', 'avg_fuel_teleop_active']):
                        top_teams = st.session_state.metrics_df.nlargest(10, 'avg_total_fuel')
                        fig = go.Figure()
                        if 'avg_fuel_auto' in top_teams.columns:
                            fig.add_trace(go.Bar(name='Auto Fuel', x=top_teams['team'], y=top_teams['avg_fuel_auto']))
                        if 'avg_fuel_teleop_active' in top_teams.columns:
                            fig.add_trace(go.Bar(name='Teleop Active Fuel', x=top_teams['team'], y=top_teams['avg_fuel_teleop_active']))
                        if 'avg_fuel_teleop_inactive' in top_teams.columns:
                            fig.add_trace(go.Bar(name='Teleop Inactive Fuel', x=top_teams['team'], y=top_teams['avg_fuel_teleop_inactive']))
                        fig.update_layout(
                            title="Auto vs Teleop Fuel Contribution for Top 10 Teams",
                            xaxis_title="Team",
                            yaxis_title="Average Fuel Scored",
                            barmode='group',
                            xaxis_tickangle=-45
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Hub Active vs Inactive Fuel":
                    if all(col in st.session_state.metrics_df.columns for col in ['avg_fuel_teleop_active', 'avg_fuel_teleop_inactive']):
                        top_teams = st.session_state.metrics_df.nlargest(15, 'avg_total_fuel')
                        fig = go.Figure()
                        fig.add_trace(go.Bar(name='Hub Active', x=top_teams['team'], y=top_teams['avg_fuel_teleop_active'], marker_color='green'))
                        fig.add_trace(go.Bar(name='Hub Inactive', x=top_teams['team'], y=top_teams['avg_fuel_teleop_inactive'], marker_color='orange'))
                        fig.update_layout(
                            title="Hub Active vs Inactive Fuel Scoring (Top 15 Teams)",
                            xaxis_title="Team",
                            yaxis_title="Average Fuel Scored",
                            barmode='group',
                            xaxis_tickangle=-45
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Fuel Efficiency Analysis":
                    if 'fuel_efficiency' in st.session_state.metrics_df.columns:
                        fig = px.scatter(
                            st.session_state.metrics_df,
                            x='avg_total_fuel',
                            y='fuel_efficiency',
                            hover_data=['team'],
                            title="Fuel Efficiency Analysis (Fuel Scored vs Attempts)",
                            labels={'avg_total_fuel': 'Average Fuel Scored', 'fuel_efficiency': 'Fuel Efficiency (%)'}
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Cycle Efficiency":
                    if 'fuel_per_cycle' in st.session_state.metrics_df.columns:
                        top_teams = st.session_state.metrics_df.nlargest(20, 'fuel_per_cycle')
                        fig = px.bar(
                            top_teams,
                            x='team',
                            y='fuel_per_cycle',
                            title="Top 20 Teams by Fuel per Cycle",
                            labels={'fuel_per_cycle': 'Fuel per Cycle', 'team': 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Endgame Climb Distribution":
                    if all(col in st.session_state.metrics_df.columns for col in ['climb_none_rate', 'climb_low_rate', 'climb_mid_rate', 'climb_high_rate']):
                        top_teams = st.session_state.metrics_df.nlargest(15, 'climb_success_rate')
                        fig = go.Figure()
                        fig.add_trace(go.Bar(name='None', x=top_teams['team'], y=top_teams['climb_none_rate'], marker_color='gray'))
                        fig.add_trace(go.Bar(name='Low', x=top_teams['team'], y=top_teams['climb_low_rate'], marker_color='yellow'))
                        fig.add_trace(go.Bar(name='Mid', x=top_teams['team'], y=top_teams['climb_mid_rate'], marker_color='orange'))
                        fig.add_trace(go.Bar(name='High', x=top_teams['team'], y=top_teams['climb_high_rate'], marker_color='green'))
                        fig.update_layout(
                            title="Endgame Climb State Distribution (Top 15 Teams)",
                            xaxis_title="Team",
                            yaxis_title="Percentage of Matches",
                            barmode='stack',
                            xaxis_tickangle=-45
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Climb Success Rate":
                    if 'climb_success_rate' in st.session_state.metrics_df.columns:
                        fig = px.bar(
                            st.session_state.metrics_df.sort_values('climb_success_rate', ascending=False).head(20),
                            x='team',
                            y='climb_success_rate',
                            title="Top 20 Teams by Climb Success Rate (Any Climb)",
                            labels={'climb_success_rate': 'Climb Success Rate (%)', 'team': 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Mobility Success Rate":
                    if 'mobility_success_rate' in st.session_state.metrics_df.columns:
                        fig = px.bar(
                            st.session_state.metrics_df.sort_values('mobility_success_rate', ascending=False).head(20),
                            x='team',
                            y='mobility_success_rate',
                            title="Top 20 Teams by Mobility Success Rate",
                            labels={'mobility_success_rate': 'Mobility Success Rate (%)', 'team': 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Consistency vs Average Points":
                    if all(col in st.session_state.metrics_df.columns for col in ['avg_points', 'std_points']):
                        fig = px.scatter(
                            st.session_state.metrics_df,
                            x='avg_points',
                            y='std_points',
                            hover_data=['team'],
                            title="Consistency Analysis (Lower Std Dev = More Consistent)",
                            labels={'avg_points': 'Average Points', 'std_points': 'Standard Deviation'}
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "OPR Ranking":
                    if 'OPR' in st.session_state.metrics_df.columns:
                        fig = px.bar(
                            st.session_state.metrics_df.sort_values('OPR', ascending=False).head(20),
                            x='team',
                            y='OPR',
                            title="Top 20 Teams by OPR (Offensive Power Rating)",
                            labels={'OPR': 'OPR', 'team': 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Win Rate Analysis":
                    if 'win_rate' in st.session_state.metrics_df.columns:
                        fig = px.bar(
                            st.session_state.metrics_df.sort_values('win_rate', ascending=False).head(20),
                            x='team',
                            y='win_rate',
                            title="Top 20 Teams by Win Rate",
                            labels={'win_rate': 'Win Rate (%)', 'team': 'Team Number'}
                        )
                        fig.update_layout(xaxis_tickangle=-45)
                        st.plotly_chart(fig, use_container_width=True)
        
        with tab3:
            st.header("MORT 11 - Team Comparison")
            
            if st.session_state.metrics_df is not None and not st.session_state.metrics_df.empty:
                teams_to_compare = st.multiselect(
                    "Select Teams to Compare",
                    options=sorted(st.session_state.metrics_df['team'].unique()),
                    max_selections=10
                )
                
                if teams_to_compare:
                    compare_df = st.session_state.metrics_df[
                        st.session_state.metrics_df['team'].isin(teams_to_compare)
                    ]
                    
                    # Radar chart for multi-dimensional comparison
                    if len(teams_to_compare) <= 5:
                        numeric_cols = [col for col in compare_df.columns 
                                       if col != 'team' and compare_df[col].dtype in [np.float64, np.int64]]
                        
                        if numeric_cols:
                            selected_metrics = st.multiselect(
                                "Select Metrics for Comparison",
                                options=numeric_cols,
                                default=numeric_cols[:6] if len(numeric_cols) >= 6 else numeric_cols
                            )
                            
                            if selected_metrics:
                                # Normalize data for radar chart
                                normalized_data = compare_df[['team'] + selected_metrics].copy()
                                for col in selected_metrics:
                                    max_val = normalized_data[col].max()
                                    if max_val > 0:
                                        normalized_data[col] = normalized_data[col] / max_val * 100
                                
                                fig = go.Figure()
                                
                                for _, row in normalized_data.iterrows():
                                    fig.add_trace(go.Scatterpolar(
                                        r=row[selected_metrics].values,
                                        theta=selected_metrics,
                                        fill='toself',
                                        name=f"Team {row['team']}"
                                    ))
                                
                                fig.update_layout(
                                    polar=dict(
                                        radialaxis=dict(
                                            visible=True,
                                            range=[0, 100]
                                        )),
                                    showlegend=True,
                                    title="Team Comparison (Normalized)"
                                )
                                
                                st.plotly_chart(fig, use_container_width=True)
                    
                    # Side-by-side comparison table
                    st.subheader("Detailed Comparison")
                    st.dataframe(compare_df, use_container_width=True, hide_index=True)
        
        with tab4:
            st.header("MORT 11 - Trends & Statistical Analysis")
            
            if team_col and 'total_points' in df.columns:
                # Time series analysis
                if 'match_id' in df.columns or 'match_number' in df.columns:
                    match_col = 'match_id' if 'match_id' in df.columns else 'match_number'
                    
                    selected_teams_trend = st.multiselect(
                        "Select Teams for Trend Analysis",
                        options=sorted(df[team_col].unique()),
                        default=sorted(df[team_col].unique())[:5]
                    )
                    
                    if selected_teams_trend:
                        trend_df = df[df[team_col].isin(selected_teams_trend)].copy()
                        trend_df = trend_df.sort_values(match_col)
                        
                        fig = px.line(
                            trend_df,
                            x=match_col,
                            y='total_points',
                            color=team_col,
                            title="Score Trends Over Matches",
                            labels={'total_points': 'Points', match_col: 'Match Number'}
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                # Statistical summary
                st.subheader("Statistical Summary")
                if 'total_points' in df.columns:
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Mean", f"{df['total_points'].mean():.2f}")
                        st.metric("Median", f"{df['total_points'].median():.2f}")
                    with col2:
                        st.metric("Std Deviation", f"{df['total_points'].std():.2f}")
                        st.metric("Variance", f"{df['total_points'].var():.2f}")
                    with col3:
                        st.metric("Min", f"{df['total_points'].min():.0f}")
                        st.metric("Max", f"{df['total_points'].max():.0f}")
        
        with tab5:
            st.header("Raw Data")
            st.dataframe(df, use_container_width=True, height=400)
            
            # Data info
            st.subheader("Data Information")
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Shape:** {df.shape[0]} rows × {df.shape[1]} columns")
                st.write(f"**Columns:** {', '.join(df.columns.tolist())}")
            with col2:
                st.write("**Data Types:**")
                st.write(df.dtypes)
    
    else:
        st.warning("Please upload a valid CSV file with FRC match data.")
else:
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, #2d2d2d 0%, #1a1a1a 100%);
            padding: 2rem;
            border-radius: 15px;
            border: 2px solid #FFD700;
            text-align: center;
            margin: 2rem 0;
        ">
            <h2 style="color: #FFD700; margin-bottom: 1rem;">👆 Please upload a CSV file to get started!</h2>
            <p style="color: #FFA500; font-size: 1.1rem;">Upload your REBUILT 2026 match data to begin analyzing team performance with MORT 11</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Show example CSV structure
    st.markdown("---")
    st.subheader("📝 Example CSV Structure")
    
    example_data = {
        'team_number': [254, 254, 254, 118, 118, 118],
        'match_number': [1, 2, 3, 1, 2, 3],
        'event_name': ['Event1', 'Event1', 'Event1', 'Event1', 'Event1', 'Event1'],
        'match_type': ['qualifier', 'qualifier', 'qualifier', 'qualifier', 'qualifier', 'qualifier'],
        'alliance_color': ['red', 'blue', 'red', 'blue', 'red', 'blue'],
        'fuel_scored_auto': [8, 10, 6, 5, 7, 4],
        'fuel_scored_teleop_active': [25, 30, 22, 18, 24, 20],
        'fuel_scored_teleop_inactive': [5, 8, 4, 3, 6, 5],
        'fuel_attempts': [45, 52, 38, 32, 42, 35],
        'mobility': [True, True, True, False, True, True],
        'endgame_climb_state': ['High', 'High', 'Mid', 'Low', 'High', 'Mid'],
        'total_cycles': [12, 15, 10, 8, 11, 9],
        'total_points': [72, 87, 70, 56, 75, 65],
        'penalties': [0, 0, 5, 0, 0, 0],
        'win_loss_tie': [1, 1, -1, -1, 1, -1]
    }
    
    example_df = pd.DataFrame(example_data)
    st.dataframe(example_df, use_container_width=True, hide_index=True)
    
    # Download example template
    csv_example = example_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Example CSV Template",
        data=csv_example,
        file_name="frc_data_template.csv",
        mime="text/csv"
    )
