# BMI Calculator Project

A comprehensive BMI (Body Mass Index) calculator project with both command-line and graphical user interface versions.

## Features

### Command-Line Version (`bmi_calculator_cli.py`)
- ✅ Interactive BMI calculation
- ✅ Input validation and error handling
- ✅ BMI categorization based on WHO standards
- ✅ Health advice based on BMI category
- ✅ Clean, user-friendly interface

### GUI Version (`bmi_calculator_gui.py`)
- ✅ Modern graphical user interface using Tkinter
- ✅ Multi-user support with data persistence
- ✅ Historical data tracking and viewing
- ✅ BMI trend analysis with interactive graphs
- ✅ Data import/export functionality (CSV)
- ✅ Comprehensive settings and data management
- ✅ Real-time BMI calculation with visual feedback

## BMI Categories

Based on WHO (World Health Organization) standards:

| Category | BMI Range | Description |
|----------|-----------|-------------|
| Underweight | < 18.5 | Below healthy weight range |
| Normal weight | 18.5 - 24.9 | Healthy weight range |
| Overweight | 25 - 29.9 | Above healthy weight range |
| Obese | ≥ 30 | Significantly above healthy weight range |

## Installation

1. **Clone or download the project files**
2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command-Line Version

Run the command-line BMI calculator:

```bash
python bmi_calculator_cli.py
```

**Features:**
- Enter weight in kilograms
- Enter height in meters
- Get instant BMI calculation and category
- Receive health advice based on your BMI

**Example:**
```
=== BMI Calculator ===
Please enter your measurements:
Weight (kg): 70
Height (m): 1.75

========================================
BMI CALCULATION RESULT
========================================
Weight: 70.0 kg
Height: 1.75 m
BMI: 22.86
Category: Normal weight
========================================
✅ Great! You're in a healthy weight range.
```

### GUI Version

Run the graphical BMI calculator:

```bash
python bmi_calculator_gui.py
```

**Features:**

#### 1. BMI Calculator Tab
- Enter user name, weight, and height
- Calculate BMI with instant results
- Save records for future reference
- Get personalized health advice

#### 2. History Tab
- View all BMI records for any user
- Sort by date (newest first)
- Track progress over time
- Export individual user data

#### 3. Analysis Tab
- Generate BMI trend graphs
- Visualize weight changes over time
- Compare against BMI category thresholds
- Interactive matplotlib charts

#### 4. Settings Tab
- Export all data to CSV
- Import data from CSV files
- Clear all data (with confirmation)
- View application information

## Data Storage

The GUI version automatically saves data to `bmi_data.json` in the same directory. This file contains:
- User profiles
- Historical BMI records
- Timestamps for each entry
- BMI categories and calculations

## Data Import/Export

### Export Data
- Click "Export Data" in Settings tab
- Choose CSV file location
- All user data will be exported with columns: User, Date, Weight, Height, BMI, Category

### Import Data
- Click "Import Data" in Settings tab
- Select CSV file with required columns
- Data will be imported and merged with existing records

## Technical Details

### Dependencies
- **Python 3.7+**
- **tkinter** - GUI framework (included with Python)
- **matplotlib** - Data visualization and plotting
- **pandas** - Data manipulation and CSV handling

### File Structure
```
bmi-calculator/
├── bmi_calculator_cli.py      # Command-line version
├── bmi_calculator_gui.py      # GUI version
├── requirements.txt           # Python dependencies
├── README.md                 # This file
└── bmi_data.json            # Data storage (created automatically)
```

### Key Classes

#### BMICalculator (CLI)
- `get_user_input()` - Validates and gets user input
- `calculate_bmi()` - Performs BMI calculation
- `categorize_bmi()` - Determines BMI category
- `display_result()` - Shows formatted results

#### BMIDataManager (GUI)
- `load_data()` - Loads data from JSON file
- `save_data()` - Saves data to JSON file
- `add_bmi_record()` - Adds new BMI record
- `get_user_records()` - Retrieves user history

#### BMICalculatorGUI (GUI)
- `create_calculator_tab()` - Main calculation interface
- `create_history_tab()` - Historical data viewing
- `create_analysis_tab()` - Trend analysis and graphs
- `create_settings_tab()` - Data management

## Error Handling

Both versions include comprehensive error handling:
- Input validation for weight and height
- Range checking for realistic values
- File I/O error handling
- User-friendly error messages
- Graceful handling of keyboard interrupts

## Future Enhancements

Potential improvements for advanced users:
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] User authentication and profiles
- [ ] Goal setting and tracking
- [ ] Integration with fitness APIs
- [ ] Mobile app version
- [ ] Advanced analytics and insights
- [ ] Multi-language support
- [ ] Dark/light theme options

## Contributing

Feel free to contribute to this project by:
1. Reporting bugs or issues
2. Suggesting new features
3. Improving code quality
4. Adding documentation
5. Creating pull requests

## License

This project is open source and available under the MIT License.

## Disclaimer

This BMI calculator is for educational and informational purposes only. It should not replace professional medical advice. Always consult with healthcare professionals for health-related decisions.

---

**Happy calculating! 🏃‍♂️💪**
