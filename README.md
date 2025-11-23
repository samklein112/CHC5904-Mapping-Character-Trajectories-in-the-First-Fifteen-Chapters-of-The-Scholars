# CHC5904-Mapping-Character-Trajectories-in-the-First-Fifteen-Chapters-of-The-Scholars
Digital spatial analysis of character trajectories in The Scholars (Rulin Waishi) - A DH project

# Spatial Analysis of *The Scholars* (Rulin Waishi)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red)
![Digital Humanities](https://img.shields.io/badge/Digital_Humanities-Project-green)

A digital humanities project analyzing character trajectories and geographical patterns in Wu Jingzi's *The Scholars* (《儒林外史》), focusing on the first fifteen chapters.

## 📖 Project Overview

This project employs computational methods to transform classical Chinese literature into structured, interactive data visualizations. By mapping character movements and spatial distributions, it reveals new insights into the social and bureaucratic structures of Ming Dynasty China.

**Key Research Questions:**
1. How does the geographic distribution of the narrative frame the social and political world of the literati?
2. What do character trajectories reveal about social status, official careers, and personal journeys?

## 🚀 Features

- **Interactive Mapping**: Visualize character trajectories on an interactive map
- **Spatial Analysis**: Analyze geographic distribution patterns across chapters
- **Character Tracking**: Trace individual character movements and relationships
- **Data Visualization**: Dynamic charts and statistics using Plotly
- **Web Interface**: User-friendly Streamlit dashboard

## 🛠 Installation & Usage

### Prerequisites
- Python 3.8+
- pip package manager

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/rulin-waishi-spatial-analysis.git
   cd rulin-waishi-spatial-analysis
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   cd src
   python main.py
   ```

### Menu Options
When running `main.py`, you can choose:
- `1`: Run location analysis (generate data)
- `2`: Launch visualization app only
- `3`: Full workflow (analysis + visualization)
- `4`: Check dependencies
- `5`: Create sample data folder
- `6`: Exit

### Direct Streamlit Access
```bash
cd src
streamlit run streamlit_app.py
```

## 📁 Project Structure

```
src/
├── main.py                      # Main menu and controller
├── location_analyzer.py         # Core text analysis class
├── streamlit_app.py            # Web visualization dashboard
├── data_scraping_single_chapter.py
└── data_scraping_all_fifteen_chapters.py

data/                           # Generated analysis results
docs/                           # Documentation and papers
```

## 🔧 Technical Stack

- **Data Processing**: Python, Pandas, Jieba
- **Visualization**: Streamlit, Plotly, Mapbox
- **Text Analysis**: Custom NER, Geocoding
- **Web Scraping**: BeautifulSoup, Requests

## 📊 Key Findings

### Spatial Narrative Patterns
- **Core Hubs**: Jiaxing (family domain), Wenshang County (examination hub), Beijing (power center)
- **Geographic Hierarchy**: Clear spatial structure reflecting social hierarchy
- **Narrative Centers**: Distinct functional zones (family, bureaucracy, examination)

### Character Mobility Insights
- **Standardized Paths**: Zhou Jin and Fan Jin follow identical bureaucratic trajectories
- **Focused Arcs**: Wang Hui's concentrated narrative in Nanchang
- **Social Archetypes**: Mobility patterns define character roles and fates

## 📈 Sample Visualizations

The application provides three main views:

1. **Data Overview**: Statistical summary and chapter-wise analysis
2. **Geographic Distribution**: Interactive map with location frequency
3. **Character Plot**: Individual character trajectories and events

## 🎯 Methodology

1. **Data Acquisition**: Web scraping from ctext.org
2. **Text Processing**: Named Entity Recognition for characters and locations
3. **Geocoding**: Historical place names to modern coordinates
4. **Data Structuring**: CSV and JSON outputs for analysis
5. **Visualization**: Interactive web dashboard

## 📚 Academic Context

This project demonstrates the application of Digital Humanities methodologies to classical Chinese literature, bridging traditional literary analysis with computational approaches.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for suggestions.

## 📄 License

This project is for academic research purposes.

## 👥 Author

**Bowen Li**  
Department of Language Science and Technology  
The Hong Kong Polytechnic University  
Course: CHC5904 Digital Studies of Chinese Culture

## 🙏 Acknowledgments

- Dr. Jing CHEN for supervision
- The Hong Kong Polytechnic University
- ctext.org for providing source texts
- Streamlit and Plotly communities