# 🚀 FeatGen - Automated Feature Generation

An intelligent Streamlit application that automatically suggests and generates new features from your CSV datasets using machine learning techniques.

## ✨ Features

### 📈 Numeric Features
- **Polynomial Features**: Generate squared, cubed, and higher-order features
- **Mathematical Transformations**: Log, square root transformations for skewed data
- **Smart Detection**: Automatically identifies suitable numeric columns

### 📅 Date Features  
- **Temporal Extraction**: Year, month, day, weekday, quarter extraction
- **Pattern Recognition**: Identifies date columns automatically
- **Seasonal Analysis**: Perfect for time-series analysis

### 📝 Text Features
- **Text Statistics**: Character count, word count, uppercase letters
- **Content Analysis**: Digit count, special character count
- **NLP Ready**: Features ready for natural language processing

## 🚀 Quick Start

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run featgen.py
```

3. Open your browser to `http://localhost:8501`

### Usage

1. **Upload Dataset**: Upload your CSV file using the sidebar
2. **Analyze**: Click "Analyze Dataset & Suggest Features" 
3. **Select Features**: Choose which features to generate with explanations
4. **Generate**: Apply selected features to your dataset
5. **Download**: Get enhanced CSV and Python code for reproduction

## 🎯 Use Cases

- **Machine Learning Preprocessing**: Enrich datasets before model training
- **Feature Engineering**: Discover non-linear relationships in data
- **Time Series Analysis**: Extract temporal patterns from dates
- **Text Analytics**: Generate features for NLP tasks
- **Data Exploration**: Understand your data better through new perspectives

## 🛠️ Technical Stack

- **Frontend**: Streamlit for interactive web interface
- **Data Processing**: Pandas, NumPy for data manipulation
- **Feature Engineering**: Scikit-learn for advanced transformations
- **Visualization**: Plotly for interactive charts
- **Date Handling**: Python-dateutil for robust date parsing

## 📊 Sample Features Generated

### For Numeric Column "income":
- `income_squared`: Captures non-linear relationships
- `income_log`: Handles skewed distributions
- `income_sqrt`: Reduces outlier impact

### For Date Column "signup_date":
- `signup_date_year`: Annual trends
- `signup_date_month`: Seasonal patterns  
- `signup_date_weekday`: Day-of-week effects

### For Text Column "description":
- `description_length`: Text complexity
- `description_word_count`: Content richness
- `description_digit_count`: Numeric content ratio

## 🔧 Architecture

The application is built with a modular architecture:

- `FeatureGenerator`: Core feature generation engine
- `analyze_dataframe()`: Intelligent column type detection
- `apply_selected_features()`: Feature transformation pipeline
- `generate_code_snippet()`: Code generation for reproducibility

## 📈 Advanced Features

- **Smart Column Detection**: Automatically identifies column types
- **Sample Value Preview**: Shows what generated features look like
- **Error Handling**: Graceful handling of edge cases
- **Code Generation**: Reproducible Python code output
- **Interactive Selection**: Choose exactly which features you want

## 🤝 Contributing

Feel free to contribute by:
- Adding new feature types
- Improving detection algorithms
- Enhancing the UI/UX
- Adding more mathematical transformations

## 📄 License

This project is part of the Hell Coder portfolio showcasing advanced data science capabilities.

---

**Built by Hell Coder** - Elite Data Scientist & AI Architect 🚀