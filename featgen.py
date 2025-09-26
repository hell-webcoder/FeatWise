"""
FeatGen - Automated Feature Generation for Machine Learning

A Streamlit application that automatically suggests and generates new features 
from uploaded CSV datasets including polynomial features, date extractions, 
and text features.

Author: Hell Coder
"""

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from datetime import datetime
import re
import io
from typing import Dict, List, Tuple, Any
import plotly.express as px
import plotly.graph_objects as go


class FeatureGenerator:
    """
    Core class for automatic feature generation and suggestion.
    Handles polynomial features, date extractions, and text features.
    """
    
    def __init__(self):
        self.generated_features = {}
        self.feature_explanations = {}
        self.sample_values = {}
        
    def analyze_dataframe(self, df: pd.DataFrame) -> Dict[str, List[Dict]]:
        """
        Analyze dataframe and suggest features for each column type.
        
        Args:
            df: Input pandas DataFrame
            
        Returns:
            Dictionary with feature suggestions categorized by type
        """
        suggestions = {
            'numeric': [],
            'date': [],
            'text': []
        }
        
        for column in df.columns:
            col_data = df[column]
            
            # Skip columns with too many missing values
            if col_data.isnull().sum() / len(col_data) > 0.5:
                continue
                
            # Detect numeric columns
            if pd.api.types.is_numeric_dtype(col_data):
                suggestions['numeric'].extend(
                    self._suggest_numeric_features(column, col_data)
                )
            
            # Detect date columns
            elif self._is_date_column(col_data):
                suggestions['date'].extend(
                    self._suggest_date_features(column, col_data)
                )
            
            # Detect text columns
            elif pd.api.types.is_string_dtype(col_data):
                suggestions['text'].extend(
                    self._suggest_text_features(column, col_data)
                )
        
        return suggestions
    
    def _suggest_numeric_features(self, column: str, data: pd.Series) -> List[Dict]:
        """Suggest polynomial and mathematical features for numeric columns."""
        suggestions = []
        
        # Skip binary columns
        unique_values = data.dropna().nunique()
        if unique_values <= 2:
            return suggestions
        
        # Polynomial features
        suggestions.extend([
            {
                'name': f'{column}_squared',
                'type': 'polynomial',
                'degree': 2,
                'explanation': f'Squared version of {column} to capture non-linear relationships',
                'sample_value': self._get_sample_value(data ** 2),
                'original_column': column
            },
            {
                'name': f'{column}_cubed',
                'type': 'polynomial', 
                'degree': 3,
                'explanation': f'Cubed version of {column} for higher-order non-linear patterns',
                'sample_value': self._get_sample_value(data ** 3),
                'original_column': column
            }
        ])
        
        # Mathematical transformations
        if (data > 0).all():  # Only for positive values
            suggestions.extend([
                {
                    'name': f'{column}_log',
                    'type': 'mathematical',
                    'explanation': f'Natural logarithm of {column} to handle skewed distributions',
                    'sample_value': self._get_sample_value(np.log(data.dropna())),
                    'original_column': column
                },
                {
                    'name': f'{column}_sqrt',
                    'type': 'mathematical',
                    'explanation': f'Square root of {column} to reduce the impact of outliers',
                    'sample_value': self._get_sample_value(np.sqrt(data.dropna())),
                    'original_column': column
                }
            ])
        
        return suggestions
    
    def _suggest_date_features(self, column: str, data: pd.Series) -> List[Dict]:
        """Suggest date part extraction features."""
        suggestions = []
        
        # Convert to datetime if not already
        try:
            date_data = pd.to_datetime(data, errors='coerce')
        except:
            return suggestions
        
        suggestions.extend([
            {
                'name': f'{column}_year',
                'type': 'date_part',
                'part': 'year',
                'explanation': f'Extract year from {column} for temporal analysis',
                'sample_value': self._get_sample_value(date_data.dt.year),
                'original_column': column
            },
            {
                'name': f'{column}_month',
                'type': 'date_part',
                'part': 'month',
                'explanation': f'Extract month from {column} to capture seasonal patterns',
                'sample_value': self._get_sample_value(date_data.dt.month),
                'original_column': column
            },
            {
                'name': f'{column}_day',
                'type': 'date_part',
                'part': 'day',
                'explanation': f'Extract day from {column} for daily pattern analysis',
                'sample_value': self._get_sample_value(date_data.dt.day),
                'original_column': column
            },
            {
                'name': f'{column}_weekday',
                'type': 'date_part',
                'part': 'weekday',
                'explanation': f'Extract weekday from {column} (0=Monday, 6=Sunday)',
                'sample_value': self._get_sample_value(date_data.dt.weekday),
                'original_column': column
            },
            {
                'name': f'{column}_quarter',
                'type': 'date_part',
                'part': 'quarter',
                'explanation': f'Extract quarter from {column} for quarterly analysis',
                'sample_value': self._get_sample_value(date_data.dt.quarter),
                'original_column': column
            }
        ])
        
        return suggestions
    
    def _suggest_text_features(self, column: str, data: pd.Series) -> List[Dict]:
        """Suggest text-based features."""
        suggestions = []
        
        # Clean text data
        text_data = data.dropna().astype(str)
        
        suggestions.extend([
            {
                'name': f'{column}_length',
                'type': 'text_length',
                'explanation': f'Character count of {column} text',
                'sample_value': self._get_sample_value(text_data.str.len()),
                'original_column': column
            },
            {
                'name': f'{column}_word_count',
                'type': 'text_words',
                'explanation': f'Word count in {column} text',
                'sample_value': self._get_sample_value(text_data.str.split().str.len()),
                'original_column': column
            },
            {
                'name': f'{column}_uppercase_count',
                'type': 'text_case',
                'explanation': f'Count of uppercase characters in {column}',
                'sample_value': self._get_sample_value(text_data.str.count(r'[A-Z]')),
                'original_column': column
            },
            {
                'name': f'{column}_digit_count',
                'type': 'text_digits',
                'explanation': f'Count of numeric digits in {column}',
                'sample_value': self._get_sample_value(text_data.str.count(r'\d')),
                'original_column': column
            },
            {
                'name': f'{column}_special_char_count',
                'type': 'text_special',
                'explanation': f'Count of special characters in {column}',
                'sample_value': self._get_sample_value(text_data.str.count(r'[^a-zA-Z0-9\s]')),
                'original_column': column
            }
        ])
        
        return suggestions
    
    def _is_date_column(self, data: pd.Series) -> bool:
        """Check if a column contains date-like data."""
        if data.dtype == 'datetime64[ns]':
            return True
        
        # Sample a few non-null values to test
        sample_data = data.dropna().head(10)
        if len(sample_data) == 0:
            return False
        
        # Try to parse as dates
        try:
            parsed = pd.to_datetime(sample_data, errors='coerce')
            # If more than 50% parse successfully, consider it a date column
            return parsed.notna().sum() / len(sample_data) > 0.5
        except:
            return False
    
    def _get_sample_value(self, data: pd.Series) -> str:
        """Get a representative sample value from the series."""
        try:
            non_null_data = data.dropna()
            if len(non_null_data) > 0:
                sample = non_null_data.iloc[0]
                if pd.isna(sample):
                    return "N/A"
                return str(round(sample, 3) if isinstance(sample, (int, float)) else sample)
            return "N/A"
        except:
            return "N/A"
    
    def apply_selected_features(self, df: pd.DataFrame, selected_features: List[Dict]) -> pd.DataFrame:
        """
        Apply selected features to the dataframe.
        
        Args:
            df: Original dataframe
            selected_features: List of feature dictionaries to apply
            
        Returns:
            New dataframe with added features
        """
        result_df = df.copy()
        
        for feature in selected_features:
            try:
                original_col = feature['original_column']
                new_col_name = feature['name']
                feature_type = feature['type']
                
                if feature_type == 'polynomial':
                    degree = feature['degree']
                    result_df[new_col_name] = df[original_col] ** degree
                
                elif feature_type == 'mathematical':
                    if 'log' in new_col_name:
                        result_df[new_col_name] = np.log(df[original_col])
                    elif 'sqrt' in new_col_name:
                        result_df[new_col_name] = np.sqrt(df[original_col])
                
                elif feature_type == 'date_part':
                    date_data = pd.to_datetime(df[original_col], errors='coerce')
                    part = feature['part']
                    if part == 'year':
                        result_df[new_col_name] = date_data.dt.year
                    elif part == 'month':
                        result_df[new_col_name] = date_data.dt.month
                    elif part == 'day':
                        result_df[new_col_name] = date_data.dt.day
                    elif part == 'weekday':
                        result_df[new_col_name] = date_data.dt.weekday
                    elif part == 'quarter':
                        result_df[new_col_name] = date_data.dt.quarter
                
                elif feature_type in ['text_length', 'text_words', 'text_case', 'text_digits', 'text_special']:
                    text_data = df[original_col].astype(str)
                    if feature_type == 'text_length':
                        result_df[new_col_name] = text_data.str.len()
                    elif feature_type == 'text_words':
                        result_df[new_col_name] = text_data.str.split().str.len()
                    elif feature_type == 'text_case':
                        result_df[new_col_name] = text_data.str.count(r'[A-Z]')
                    elif feature_type == 'text_digits':
                        result_df[new_col_name] = text_data.str.count(r'\d')
                    elif feature_type == 'text_special':
                        result_df[new_col_name] = text_data.str.count(r'[^a-zA-Z0-9\s]')
                        
            except Exception as e:
                st.warning(f"Could not generate feature {feature['name']}: {str(e)}")
                continue
        
        return result_df
    
    def generate_code_snippet(self, selected_features: List[Dict]) -> str:
        """Generate Python code to reproduce the transformations."""
        code_lines = [
            "import pandas as pd",
            "import numpy as np",
            "from datetime import datetime",
            "",
            "def apply_feature_transformations(df):",
            "    \"\"\"Apply the selected feature transformations to the dataframe.\"\"\"",
            "    result_df = df.copy()",
            ""
        ]
        
        for feature in selected_features:
            original_col = feature['original_column']
            new_col_name = feature['name']
            feature_type = feature['type']
            
            if feature_type == 'polynomial':
                degree = feature['degree']
                code_lines.append(f"    # {feature['explanation']}")
                code_lines.append(f"    result_df['{new_col_name}'] = df['{original_col}'] ** {degree}")
                code_lines.append("")
            
            elif feature_type == 'mathematical':
                code_lines.append(f"    # {feature['explanation']}")
                if 'log' in new_col_name:
                    code_lines.append(f"    result_df['{new_col_name}'] = np.log(df['{original_col}'])")
                elif 'sqrt' in new_col_name:
                    code_lines.append(f"    result_df['{new_col_name}'] = np.sqrt(df['{original_col}'])")
                code_lines.append("")
            
            elif feature_type == 'date_part':
                part = feature['part']
                code_lines.append(f"    # {feature['explanation']}")
                code_lines.append(f"    date_data = pd.to_datetime(df['{original_col}'], errors='coerce')")
                code_lines.append(f"    result_df['{new_col_name}'] = date_data.dt.{part}")
                code_lines.append("")
            
            elif feature_type in ['text_length', 'text_words', 'text_case', 'text_digits', 'text_special']:
                code_lines.append(f"    # {feature['explanation']}")
                code_lines.append(f"    text_data = df['{original_col}'].astype(str)")
                if feature_type == 'text_length':
                    code_lines.append(f"    result_df['{new_col_name}'] = text_data.str.len()")
                elif feature_type == 'text_words':
                    code_lines.append(f"    result_df['{new_col_name}'] = text_data.str.split().str.len()")
                elif feature_type == 'text_case':
                    code_lines.append(f"    result_df['{new_col_name}'] = text_data.str.count(r'[A-Z]')")
                elif feature_type == 'text_digits':
                    code_lines.append(f"    result_df['{new_col_name}'] = text_data.str.count(r'\\d')")
                elif feature_type == 'text_special':
                    code_lines.append(f"    result_df['{new_col_name}'] = text_data.str.count(r'[^a-zA-Z0-9\\s]')")
                code_lines.append("")
        
        code_lines.extend([
            "    return result_df",
            "",
            "# Usage example:",
            "# df_with_features = apply_feature_transformations(your_dataframe)"
        ])
        
        return "\n".join(code_lines)


def main():
    """Main Streamlit application."""
    
    # Page configuration
    st.set_page_config(
        page_title="FeatGen - Automated Feature Generation",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # App header
    st.title("🚀 FeatGen - Automated Feature Generation")
    st.markdown("""
    **Transform your datasets with AI-powered feature engineering!**
    
    Upload your CSV file and let FeatGen automatically suggest powerful new features:
    - 📈 Polynomial features for numeric data
    - 📅 Date part extractions for temporal analysis  
    - 📝 Text features for natural language processing
    """)
    
    # Initialize feature generator
    if 'feature_generator' not in st.session_state:
        st.session_state.feature_generator = FeatureGenerator()
    
    # Sidebar for file upload
    with st.sidebar:
        st.header("📂 Data Upload")
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type="csv",
            help="Upload your dataset to get started with feature generation"
        )
        
        if uploaded_file is not None:
            try:
                # Load the dataset
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ Dataset loaded successfully!")
                st.info(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
                
                # Store in session state
                st.session_state.original_df = df
                
            except Exception as e:
                st.error(f"❌ Error loading file: {str(e)}")
                return
    
    # Main content area
    if 'original_df' in st.session_state:
        df = st.session_state.original_df
        
        # Dataset overview
        st.header("📊 Dataset Overview")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Data Preview")
            st.dataframe(df.head(10), use_container_width=True)
        
        with col2:
            st.subheader("Column Information")
            info_df = pd.DataFrame({
                'Column': df.columns,
                'Type': df.dtypes.astype(str),
                'Non-Null Count': df.count(),
                'Null Count': df.isnull().sum()
            })
            st.dataframe(info_df, use_container_width=True)
        
        # Feature suggestion
        st.header("🎯 Suggested Features")
        
        if st.button("🔍 Analyze Dataset & Suggest Features"):
            with st.spinner("Analyzing your dataset and generating feature suggestions..."):
                suggestions = st.session_state.feature_generator.analyze_dataframe(df)
                st.session_state.feature_suggestions = suggestions
        
        # Display suggestions and allow selection
        if 'feature_suggestions' in st.session_state:
            suggestions = st.session_state.feature_suggestions
            selected_features = []
            
            # Numeric features
            if suggestions['numeric']:
                st.subheader("📈 Numeric Features")
                for feature in suggestions['numeric']:
                    col1, col2, col3 = st.columns([1, 3, 1])
                    with col1:
                        selected = st.checkbox(
                            f"Select",
                            key=f"select_{feature['name']}",
                            help=f"Add {feature['name']} to your dataset"
                        )
                    with col2:
                        st.write(f"**{feature['name']}**")
                        st.write(f"*{feature['explanation']}*")
                        st.write(f"Sample value: `{feature['sample_value']}`")
                    
                    if selected:
                        selected_features.append(feature)
            
            # Date features
            if suggestions['date']:
                st.subheader("📅 Date Features")
                for feature in suggestions['date']:
                    col1, col2, col3 = st.columns([1, 3, 1])
                    with col1:
                        selected = st.checkbox(
                            f"Select",
                            key=f"select_{feature['name']}",
                            help=f"Add {feature['name']} to your dataset"
                        )
                    with col2:
                        st.write(f"**{feature['name']}**")
                        st.write(f"*{feature['explanation']}*")
                        st.write(f"Sample value: `{feature['sample_value']}`")
                    
                    if selected:
                        selected_features.append(feature)
            
            # Text features
            if suggestions['text']:
                st.subheader("📝 Text Features")
                for feature in suggestions['text']:
                    col1, col2, col3 = st.columns([1, 3, 1])
                    with col1:
                        selected = st.checkbox(
                            f"Select",
                            key=f"select_{feature['name']}",
                            help=f"Add {feature['name']} to your dataset"
                        )
                    with col2:
                        st.write(f"**{feature['name']}**")
                        st.write(f"*{feature['explanation']}*")
                        st.write(f"Sample value: `{feature['sample_value']}`")
                    
                    if selected:
                        selected_features.append(feature)
            
            # Apply selected features
            if selected_features:
                st.header("⚙️ Apply Selected Features")
                
                if st.button("🚀 Generate New Features"):
                    with st.spinner("Generating selected features..."):
                        enhanced_df = st.session_state.feature_generator.apply_selected_features(
                            df, selected_features
                        )
                        st.session_state.enhanced_df = enhanced_df
                        st.session_state.selected_features = selected_features
                        st.success(f"✅ Successfully generated {len(selected_features)} new features!")
            
            # Display enhanced dataset
            if 'enhanced_df' in st.session_state:
                enhanced_df = st.session_state.enhanced_df
                
                st.header("📋 Enhanced Dataset Preview")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Original Columns", df.shape[1])
                with col2:
                    st.metric("New Columns", enhanced_df.shape[1] - df.shape[1])
                
                # Show new columns only
                new_columns = [col for col in enhanced_df.columns if col not in df.columns]
                if new_columns:
                    st.subheader("🆕 New Features")
                    st.dataframe(enhanced_df[new_columns].head(10), use_container_width=True)
                
                # Full dataset preview
                st.subheader("📊 Complete Enhanced Dataset")
                st.dataframe(enhanced_df.head(10), use_container_width=True)
                
                # Download section
                st.header("📥 Download Enhanced Dataset")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # CSV download
                    csv = enhanced_df.to_csv(index=False)
                    st.download_button(
                        label="📄 Download CSV",
                        data=csv,
                        file_name="enhanced_dataset.csv",
                        mime="text/csv",
                        help="Download the enhanced dataset as CSV"
                    )
                
                with col2:
                    # Code snippet download
                    if 'selected_features' in st.session_state:
                        code_snippet = st.session_state.feature_generator.generate_code_snippet(
                            st.session_state.selected_features
                        )
                        st.download_button(
                            label="🐍 Download Python Code",
                            data=code_snippet,
                            file_name="feature_transformations.py",
                            mime="text/plain",
                            help="Download Python code to reproduce these transformations"
                        )
                
                # Code preview
                st.header("💻 Generated Python Code")
                if 'selected_features' in st.session_state:
                    code_snippet = st.session_state.feature_generator.generate_code_snippet(
                        st.session_state.selected_features
                    )
                    st.code(code_snippet, language="python")
    
    else:
        # Welcome message when no file is uploaded
        st.info("👈 Please upload a CSV file to get started with automated feature generation!")
        
        # Sample dataset option
        st.header("🎮 Try with Sample Data")
        if st.button("📊 Load Sample Dataset"):
            # Create a sample dataset
            np.random.seed(42)
            sample_data = {
                'customer_id': range(1, 101),
                'age': np.random.randint(18, 80, 100),
                'income': np.random.normal(50000, 15000, 100),
                'signup_date': pd.date_range('2020-01-01', periods=100, freq='D'),
                'product_description': [f"Product {i} with features" for i in range(1, 101)],
                'rating': np.random.uniform(1, 5, 100)
            }
            sample_df = pd.DataFrame(sample_data)
            st.session_state.original_df = sample_df
            st.success("✅ Sample dataset loaded! Scroll up to see the analysis.")
            st.experimental_rerun()


if __name__ == "__main__":
    main()