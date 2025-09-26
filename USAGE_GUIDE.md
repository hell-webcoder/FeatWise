# 🚀 FeatGen Usage Guide

## Quick Start Options

FeatGen offers multiple ways to use automated feature generation:

### 1. 🌐 Web Interface (Recommended)
Open `featgen_web.html` in your browser for a user-friendly interface.

**Features:**
- Drag & drop CSV upload
- Interactive feature selection
- Real-time preview
- Download enhanced dataset and code

**How to use:**
1. Open `featgen_web.html` in any modern web browser
2. Upload your CSV file or use the demo data
3. Click "Analyze Dataset & Suggest Features" 
4. Select desired features from the suggestions
5. Generate and download your enhanced dataset

### 2. 🐍 Python Script (Standalone)
Use `featgen_simple.py` for command-line processing.

```bash
# Run the demo
python3 featgen_simple.py

# This will create:
# - sample_dataset.csv (demo data)
# - enhanced_dataset.csv (with new features)
# - feature_transformations.py (reproducible code)
```

### 3. 📊 Streamlit App (Advanced)
If you have Streamlit installed:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run featgen.py
```

## Feature Types Supported

### 📈 Numeric Features
- **Polynomial Features**: x², x³ for capturing non-linear relationships
- **Mathematical Transformations**: log(x), √x for handling skewed data
- **Auto-detection**: Identifies numeric columns automatically

### 📅 Date Features
- **Temporal Parts**: Year, month, day, weekday, quarter
- **Pattern Recognition**: Supports multiple date formats
- **Seasonal Analysis**: Perfect for time-series forecasting

### 📝 Text Features
- **Length Metrics**: Character count, word count
- **Content Analysis**: Uppercase letters, digits, special characters
- **NLP Preparation**: Ready for natural language processing

## Example Workflow

### Input CSV:
```csv
customer_id,age,income,signup_date,description,rating
1,25,50000,2020-01-15,Premium product,4.5
2,34,75000,2020-03-22,Standard item,3.8
```

### Generated Features:
```csv
age_squared,age_log,income_sqrt,signup_date_year,signup_date_month,description_length,description_word_count
625.0,3.219,223.607,2020,1,15,2
1156.0,3.526,273.861,2020,3,13,2
```

## Use Cases

### 🤖 Machine Learning Preprocessing
- Create polynomial features for linear models
- Extract temporal patterns for forecasting
- Generate text statistics for NLP pipelines

### 📊 Data Analysis
- Discover non-linear relationships in numeric data
- Analyze seasonal trends from dates
- Understand text complexity patterns

### 🔬 Feature Engineering
- Automated feature discovery
- Reproducible transformations
- Code generation for production use

## Tips for Best Results

### ✅ Do:
- Clean your data before uploading
- Select features that make business sense
- Test generated features with your models
- Use the generated code for production

### ❌ Avoid:
- Selecting too many correlated features
- Using log transforms on negative values
- Ignoring the feature explanations
- Skipping validation of generated features

## File Outputs

### Enhanced Dataset CSV
- Original columns + new features
- Same row count as input
- Ready for machine learning

### Python Code
- Reproducible transformations
- Error handling included
- Easy to integrate in pipelines

## Troubleshooting

### Common Issues:

**"Feature generation failed"**
- Check for missing values in source columns
- Ensure numeric columns contain valid numbers
- Verify date columns use supported formats

**"Empty sample values"**
- Data might have too many null values
- Try cleaning your dataset first
- Check column data types

**"Code doesn't work"**
- Ensure required libraries are installed
- Check file paths in generated code
- Verify input data format matches

### Supported Date Formats:
- YYYY-MM-DD (2020-01-15)
- MM/DD/YYYY (01/15/2020)
- MM-DD-YYYY (01-15-2020)
- YYYY/MM/DD (2020/01/15)

### Performance Notes:
- Web interface: Works with files up to 10MB
- Python script: No size limit (memory dependent)
- Large datasets: Use Python script for better performance

## Integration Examples

### With Pandas:
```python
import pandas as pd
from featgen_simple import SimpleFeatureGenerator

# Load your data
df = pd.read_csv('your_data.csv')

# Convert to required format
data = df.to_dict('records')

# Generate features
generator = SimpleFeatureGenerator()
suggestions = generator.suggest_features(data)
enhanced_data = generator.apply_selected_features(data, selected_features)

# Convert back to DataFrame
enhanced_df = pd.DataFrame(enhanced_data)
```

### With Scikit-learn:
```python
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# After generating features
X = enhanced_df.drop('target', axis=1)
y = enhanced_df['target']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = RandomForestClassifier()
model.fit(X_train, y_train)
```

## Advanced Configuration

### Custom Feature Types:
Extend the `SimpleFeatureGenerator` class to add your own feature types:

```python
def _suggest_custom_features(self, data, column):
    # Your custom feature logic here
    return custom_features
```

### Batch Processing:
Process multiple files:

```python
import glob

for file_path in glob.glob('data/*.csv'):
    data = generator.load_csv(file_path)
    enhanced_data = generator.apply_selected_features(data, features)
    output_path = file_path.replace('.csv', '_enhanced.csv')
    generator.save_csv(enhanced_data, output_path)
```

## Support

For issues or questions:
1. Check this usage guide
2. Review the generated code comments
3. Test with sample data first
4. Validate feature selections make sense for your use case

---

**Built by Hell Coder** - Elite Data Scientist & AI Architect 🚀