# Nigeria Inflation Analysis Dashboard (1960 - 2019)

## Overview

This project delivers a comprehensive, data-driven analysis of Nigeria's inflation trends spanning nearly six decades, from 1960 to 2019. Presented through an interactive web-based dashboard with a sophisticated dark forest aesthetic, it combines advanced data processing, statistical insights, and high-quality visualizations to provide stakeholders with actionable economic intelligence.

The analysis encompasses historical patterns, volatility assessments, and predictive insights, enabling users to explore Nigeria's economic evolution through an intuitive, visually engaging interface.

---

## Key Features

### Interactive Dashboard
- **Real-time Exploration**: Navigate through decades of inflation data with dynamic charts and filters.
- **Key Metrics Display**: Instant access to critical indicators such as average inflation rates, peaks, and volatility measures.
- **Responsive Design**: Optimized for desktop and mobile viewing, featuring a modern glassmorphism UI inspired by a dark forest theme.

### Analytical Visualizations
- **Historical Trend Analysis**: Line charts illustrating inflation trajectories across different economic eras.
- **Decade-by-Decade Breakdown**: Comparative bar charts highlighting performance variations.
- **Statistical Distributions**: Histograms and box plots revealing data dispersion and outliers.

### Executive Summary Slides
- **Presentation-Ready Graphics**: High-resolution PNG images suitable for reports, presentations, and publications.
- **Carousel Format**: Seamless navigation through key findings and visual summaries.

---

## Economic Insights

### Historical Trajectory
The dataset reveals three primary economic phases:

1. **Post-Independence Stability (1960s)**: Inflation remained low and stable, with an average rate of approximately 3.5%, reflecting a period of relative economic calm following Nigeria's independence.

2. **Hyperinflation Era (1988 - 1996)**: Marked by extreme volatility, this period saw inflation peak at 72.8% in 1995, driven by structural economic challenges, policy shifts, and external shocks.

3. **Modern Stabilization (2000s - 2019)**: Inflation stabilized at higher levels, typically ranging from 11-15%, indicative of improved monetary policies and global economic integration.

### Statistical Highlights
- **Peak Inflation Rate**: 72.8% (1995)
- **Lowest Rate**: -3.7% (1967), a deflationary episode associated with internal conflict.
- **Average Inflation (1960-2019)**: 15.8%
- **Standard Deviation**: 15.4%, highlighting significant volatility influenced by geopolitical events, oil price fluctuations, and domestic policies.
- **Trend Analysis**: Post-2000, inflation has shown a downward trajectory, with occasional spikes correlating to global economic crises.

These insights underscore the impact of macroeconomic policies, external dependencies (e.g., oil revenues), and structural reforms on Nigeria's inflationary landscape.

---

## Project Structure

- `index.html`: Main dashboard interface, integrating HTML5, CSS3, and JavaScript for a seamless user experience.
- `style.css`: Custom stylesheet implementing the dark forest theme with glassmorphism effects, utilizing Inter and Outfit fonts.
- `script.js`: Client-side scripting for interactive visualizations powered by Chart.js and Lucide Icons.
- `analyze_data.py`: Python script for data preprocessing, cleaning, and statistical computations using Pandas and NumPy.
- `generate_visuals.py`: Visualization generation script employing Matplotlib and Seaborn for high-quality static images.
- `inflation_analysis.json`: Processed dataset in JSON format, serving as the data backend for the dashboard.
- `visualizations/`: Directory housing generated PNG assets for executive summaries and presentations.
- `data.js`: Supplementary data handling script (if applicable).
- `README.md`: This documentation file.
- `walkthrough.md`: Detailed user guide and technical walkthrough.

---

## Data Sources and Methodology

### Data Sources
- Primary data sourced from official Nigerian government publications and international economic databases (e.g., World Bank, IMF archives).
- Dataset covers monthly inflation rates from 1960 to 2019, ensuring comprehensive temporal coverage.

### Methodology
- **Data Processing**: Raw data undergoes cleaning, outlier detection, and normalization using Python's Pandas library.
- **Statistical Analysis**: Computations include mean, standard deviation, trend analysis, and era-based segmentation.
- **Visualization**: Charts are generated using Matplotlib and Seaborn, with interactive elements handled via Chart.js for web deployment.
- **Quality Assurance**: All scripts include error handling and validation to maintain data integrity.

---

## Prerequisites and Installation

### Requirements
- **Python 3.x**: For running analysis and visualization scripts.
- **Web Browser**: Modern browser (Chrome, Firefox, Safari) for dashboard access.
- **Libraries**: Pandas, NumPy, Matplotlib, Seaborn (install via pip).

### Setup Instructions
1. **Clone or Download**: Ensure the project files are in your local directory.
2. **Install Dependencies**:
   ```powershell
   pip install pandas numpy matplotlib seaborn
   ```
3. **Run Analysis Scripts**:
   ```powershell
   python analyze_data.py
   python generate_visuals.py
   ```
4. **Launch Dashboard**: Open `index.html` in a web browser. For optimal performance, use a local server (e.g., via Python's `http.server`):
   ```powershell
   python -m http.server 8000
   ```
   Then navigate to `http://localhost:8000/index.html`.

---

## Usage

### Viewing the Dashboard
- Access the interactive elements to filter by year, decade, or metric.
- Hover over charts for detailed tooltips and export options for images.

### Re-running Analysis
- Execute the Python scripts to regenerate insights and visualizations based on updated data.
- Ensure data integrity by verifying `inflation_analysis.json` post-processing.

---

## Technologies and Tools

- **Frontend**: HTML5, CSS3, JavaScript, Chart.js, Lucide Icons
- **Backend Processing**: Python 3.x, Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Design**: Custom dark forest theme with glassmorphism, Inter & Outfit typography, emerald forest color palette
- **Development Environment**: Compatible with Windows, macOS, and Linux

---

## Future Enhancements

- Integration of machine learning models for inflation forecasting.
- Expansion to include additional economic indicators (e.g., GDP, unemployment).
- API development for real-time data feeds.
- Enhanced mobile responsiveness and accessibility features.

---

## Contributing

Contributions are welcome. Please fork the repository, make improvements, and submit a pull request. Ensure adherence to coding standards and include documentation for new features.

---

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## Contact

For questions or feedback, please contact:
- **Name**: Godwin Akachukwu
- **Email**: ggodsvessel@gmail.com
- **LinkedIn**: [linkedin.com/in/godwingodsvessel](www.linkedin.com/in/godwingodsvessel)
---

*Developed for advanced economic analysis and professional presentation.*
