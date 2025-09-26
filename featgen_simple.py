"""
FeatGen Simple - Automated Feature Generation (Standalone Version)

A Python script that demonstrates automated feature generation concepts 
without external dependencies. This is the core feature generation logic
that can be integrated with any web framework.

Author: Hell Coder
"""

import csv
import json
import datetime
import re
import math
from typing import Dict, List, Tuple, Any, Optional


class SimpleFeatureGenerator:
    """
    Core class for automatic feature generation and suggestion.
    Pure Python implementation without external dependencies.
    """
    
    def __init__(self):
        self.generated_features = {}
        self.feature_explanations = {}
        self.sample_values = {}
        
    def load_csv(self, filepath: str) -> List[Dict]:
        """Load CSV file and return as list of dictionaries."""
        data = []
        with open(filepath, 'r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
        return data
    
    def save_csv(self, data: List[Dict], filepath: str):
        """Save data as CSV file."""
        if not data:
            return
        
        fieldnames = data[0].keys()
        with open(filepath, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    
    def analyze_column_types(self, data: List[Dict]) -> Dict[str, str]:
        """Analyze and detect column data types."""
        if not data:
            return {}
        
        column_types = {}
        columns = data[0].keys()
        
        for column in columns:
            column_types[column] = self._detect_column_type(data, column)
        
        return column_types
    
    def _detect_column_type(self, data: List[Dict], column: str) -> str:
        """Detect the type of a specific column."""
        values = [row.get(column, '') for row in data if row.get(column, '').strip()]
        
        if not values:
            return 'unknown'
        
        # Check for numeric (int/float)
        numeric_count = 0
        for value in values[:min(10, len(values))]:  # Sample first 10 values
            try:
                float(value)
                numeric_count += 1
            except ValueError:
                pass
        
        if numeric_count / len(values[:10]) > 0.8:
            return 'numeric'
        
        # Check for dates
        date_count = 0
        for value in values[:min(10, len(values))]:
            if self._is_date_string(value):
                date_count += 1
        
        if date_count / len(values[:10]) > 0.5:
            return 'date'
        
        # Default to text
        return 'text'
    
    def _is_date_string(self, value: str) -> bool:
        """Check if a string represents a date."""
        date_patterns = [
            r'\d{4}-\d{2}-\d{2}',  # YYYY-MM-DD
            r'\d{2}/\d{2}/\d{4}',  # MM/DD/YYYY
            r'\d{2}-\d{2}-\d{4}',  # MM-DD-YYYY
            r'\d{4}/\d{2}/\d{2}',  # YYYY/MM/DD
        ]
        
        for pattern in date_patterns:
            if re.match(pattern, value.strip()):
                return True
        
        return False
    
    def suggest_features(self, data: List[Dict]) -> Dict[str, List[Dict]]:
        """Analyze data and suggest features for each column type."""
        column_types = self.analyze_column_types(data)
        suggestions = {
            'numeric': [],
            'date': [],
            'text': []
        }
        
        for column, col_type in column_types.items():
            if col_type == 'numeric':
                suggestions['numeric'].extend(
                    self._suggest_numeric_features(data, column)
                )
            elif col_type == 'date':
                suggestions['date'].extend(
                    self._suggest_date_features(data, column)
                )
            elif col_type == 'text':
                suggestions['text'].extend(
                    self._suggest_text_features(data, column)
                )
        
        return suggestions
    
    def _suggest_numeric_features(self, data: List[Dict], column: str) -> List[Dict]:
        """Suggest polynomial and mathematical features for numeric columns."""
        suggestions = []
        
        # Get sample values for preview
        sample_values = []
        for row in data[:3]:
            try:
                value = float(row.get(column, 0))
                sample_values.append(value)
            except ValueError:
                continue
        
        if not sample_values:
            return suggestions
        
        sample_val = sample_values[0]
        
        # Polynomial features
        suggestions.extend([
            {
                'name': f'{column}_squared',
                'type': 'polynomial',
                'degree': 2,
                'explanation': f'Squared version of {column} to capture non-linear relationships',
                'sample_value': f'{sample_val ** 2:.3f}',
                'original_column': column
            },
            {
                'name': f'{column}_cubed',
                'type': 'polynomial',
                'degree': 3,
                'explanation': f'Cubed version of {column} for higher-order non-linear patterns',
                'sample_value': f'{sample_val ** 3:.3f}',
                'original_column': column
            }
        ])
        
        # Mathematical transformations (only for positive values)
        if sample_val > 0:
            suggestions.extend([
                {
                    'name': f'{column}_log',
                    'type': 'mathematical',
                    'explanation': f'Natural logarithm of {column} to handle skewed distributions',
                    'sample_value': f'{math.log(sample_val):.3f}',
                    'original_column': column
                },
                {
                    'name': f'{column}_sqrt',
                    'type': 'mathematical',
                    'explanation': f'Square root of {column} to reduce the impact of outliers',
                    'sample_value': f'{math.sqrt(sample_val):.3f}',
                    'original_column': column
                }
            ])
        
        return suggestions
    
    def _suggest_date_features(self, data: List[Dict], column: str) -> List[Dict]:
        """Suggest date part extraction features."""
        suggestions = []
        
        # Get a sample date
        sample_date_str = None
        for row in data:
            if row.get(column, '').strip():
                sample_date_str = row[column].strip()
                break
        
        if not sample_date_str:
            return suggestions
        
        # Try to parse the date
        sample_date = self._parse_date_string(sample_date_str)
        if not sample_date:
            return suggestions
        
        suggestions.extend([
            {
                'name': f'{column}_year',
                'type': 'date_part',
                'part': 'year',
                'explanation': f'Extract year from {column} for temporal analysis',
                'sample_value': str(sample_date.year),
                'original_column': column
            },
            {
                'name': f'{column}_month',
                'type': 'date_part',
                'part': 'month',
                'explanation': f'Extract month from {column} to capture seasonal patterns',
                'sample_value': str(sample_date.month),
                'original_column': column
            },
            {
                'name': f'{column}_day',
                'type': 'date_part',
                'part': 'day',
                'explanation': f'Extract day from {column} for daily pattern analysis',
                'sample_value': str(sample_date.day),
                'original_column': column
            },
            {
                'name': f'{column}_weekday',
                'type': 'date_part',
                'part': 'weekday',
                'explanation': f'Extract weekday from {column} (0=Monday, 6=Sunday)',
                'sample_value': str(sample_date.weekday()),
                'original_column': column
            },
            {
                'name': f'{column}_quarter',
                'type': 'date_part',
                'part': 'quarter',
                'explanation': f'Extract quarter from {column} for quarterly analysis',
                'sample_value': str((sample_date.month - 1) // 3 + 1),
                'original_column': column
            }
        ])
        
        return suggestions
    
    def _suggest_text_features(self, data: List[Dict], column: str) -> List[Dict]:
        """Suggest text-based features."""
        suggestions = []
        
        # Get a sample text
        sample_text = None
        for row in data:
            if row.get(column, '').strip():
                sample_text = row[column].strip()
                break
        
        if not sample_text:
            return suggestions
        
        suggestions.extend([
            {
                'name': f'{column}_length',
                'type': 'text_length',
                'explanation': f'Character count of {column} text',
                'sample_value': str(len(sample_text)),
                'original_column': column
            },
            {
                'name': f'{column}_word_count',
                'type': 'text_words',
                'explanation': f'Word count in {column} text',
                'sample_value': str(len(sample_text.split())),
                'original_column': column
            },
            {
                'name': f'{column}_uppercase_count',
                'type': 'text_case',
                'explanation': f'Count of uppercase characters in {column}',
                'sample_value': str(sum(1 for c in sample_text if c.isupper())),
                'original_column': column
            },
            {
                'name': f'{column}_digit_count',
                'type': 'text_digits',
                'explanation': f'Count of numeric digits in {column}',
                'sample_value': str(sum(1 for c in sample_text if c.isdigit())),
                'original_column': column
            },
            {
                'name': f'{column}_special_char_count',
                'type': 'text_special',
                'explanation': f'Count of special characters in {column}',
                'sample_value': str(sum(1 for c in sample_text if not c.isalnum() and not c.isspace())),
                'original_column': column
            }
        ])
        
        return suggestions
    
    def _parse_date_string(self, date_str: str) -> Optional[datetime.datetime]:
        """Parse a date string using common formats."""
        formats = [
            '%Y-%m-%d',
            '%m/%d/%Y',
            '%m-%d-%Y',
            '%Y/%m/%d',
            '%Y-%m-%d %H:%M:%S',
            '%m/%d/%Y %H:%M:%S'
        ]
        
        for fmt in formats:
            try:
                return datetime.datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        
        return None
    
    def apply_selected_features(self, data: List[Dict], selected_features: List[Dict]) -> List[Dict]:
        """Apply selected features to the data."""
        result_data = []
        
        for row in data:
            new_row = row.copy()
            
            for feature in selected_features:
                try:
                    original_col = feature['original_column']
                    new_col_name = feature['name']
                    feature_type = feature['type']
                    
                    original_value = row.get(original_col, '')
                    
                    if feature_type == 'polynomial':
                        try:
                            value = float(original_value)
                            degree = feature['degree']
                            new_row[new_col_name] = str(value ** degree)
                        except (ValueError, TypeError):
                            new_row[new_col_name] = ''
                    
                    elif feature_type == 'mathematical':
                        try:
                            value = float(original_value)
                            if 'log' in new_col_name and value > 0:
                                new_row[new_col_name] = str(math.log(value))
                            elif 'sqrt' in new_col_name and value >= 0:
                                new_row[new_col_name] = str(math.sqrt(value))
                            else:
                                new_row[new_col_name] = ''
                        except (ValueError, TypeError):
                            new_row[new_col_name] = ''
                    
                    elif feature_type == 'date_part':
                        date_obj = self._parse_date_string(str(original_value))
                        if date_obj:
                            part = feature['part']
                            if part == 'year':
                                new_row[new_col_name] = str(date_obj.year)
                            elif part == 'month':
                                new_row[new_col_name] = str(date_obj.month)
                            elif part == 'day':
                                new_row[new_col_name] = str(date_obj.day)
                            elif part == 'weekday':
                                new_row[new_col_name] = str(date_obj.weekday())
                            elif part == 'quarter':
                                new_row[new_col_name] = str((date_obj.month - 1) // 3 + 1)
                        else:
                            new_row[new_col_name] = ''
                    
                    elif feature_type in ['text_length', 'text_words', 'text_case', 'text_digits', 'text_special']:
                        text_value = str(original_value)
                        
                        if feature_type == 'text_length':
                            new_row[new_col_name] = str(len(text_value))
                        elif feature_type == 'text_words':
                            new_row[new_col_name] = str(len(text_value.split()))
                        elif feature_type == 'text_case':
                            new_row[new_col_name] = str(sum(1 for c in text_value if c.isupper()))
                        elif feature_type == 'text_digits':
                            new_row[new_col_name] = str(sum(1 for c in text_value if c.isdigit()))
                        elif feature_type == 'text_special':
                            new_row[new_col_name] = str(sum(1 for c in text_value if not c.isalnum() and not c.isspace()))
                
                except Exception as e:
                    print(f"Warning: Could not generate feature {feature['name']}: {str(e)}")
                    new_row[new_col_name] = ''
            
            result_data.append(new_row)
        
        return result_data
    
    def generate_code_snippet(self, selected_features: List[Dict]) -> str:
        """Generate Python code to reproduce the transformations."""
        code_lines = [
            "import csv",
            "import datetime",
            "import math",
            "import re",
            "",
            "def apply_feature_transformations(input_csv, output_csv):",
            "    \"\"\"Apply the selected feature transformations to CSV data.\"\"\"",
            "    ",
            "    # Load data",
            "    data = []",
            "    with open(input_csv, 'r', newline='', encoding='utf-8') as file:",
            "        reader = csv.DictReader(file)",
            "        for row in reader:",
            "            data.append(row)",
            "    ",
            "    # Apply transformations",
            "    result_data = []",
            "    for row in data:",
            "        new_row = row.copy()",
            ""
        ]
        
        for feature in selected_features:
            original_col = feature['original_column']
            new_col_name = feature['name']
            feature_type = feature['type']
            
            code_lines.append(f"        # {feature['explanation']}")
            code_lines.append(f"        try:")
            
            if feature_type == 'polynomial':
                degree = feature['degree']
                code_lines.append(f"            value = float(row.get('{original_col}', 0))")
                code_lines.append(f"            new_row['{new_col_name}'] = str(value ** {degree})")
            
            elif feature_type == 'mathematical':
                if 'log' in new_col_name:
                    code_lines.append(f"            value = float(row.get('{original_col}', 1))")
                    code_lines.append(f"            if value > 0:")
                    code_lines.append(f"                new_row['{new_col_name}'] = str(math.log(value))")
                    code_lines.append(f"            else:")
                    code_lines.append(f"                new_row['{new_col_name}'] = ''")
                elif 'sqrt' in new_col_name:
                    code_lines.append(f"            value = float(row.get('{original_col}', 0))")
                    code_lines.append(f"            if value >= 0:")
                    code_lines.append(f"                new_row['{new_col_name}'] = str(math.sqrt(value))")
                    code_lines.append(f"            else:")
                    code_lines.append(f"                new_row['{new_col_name}'] = ''")
            
            elif feature_type == 'date_part':
                part = feature['part']
                code_lines.append(f"            date_str = str(row.get('{original_col}', ''))")
                code_lines.append(f"            # Try to parse date (add your date formats as needed)")
                code_lines.append(f"            formats = ['%Y-%m-%d', '%m/%d/%Y', '%m-%d-%Y', '%Y/%m/%d']")
                code_lines.append(f"            date_obj = None")
                code_lines.append(f"            for fmt in formats:")
                code_lines.append(f"                try:")
                code_lines.append(f"                    date_obj = datetime.datetime.strptime(date_str, fmt)")
                code_lines.append(f"                    break")
                code_lines.append(f"                except ValueError:")
                code_lines.append(f"                    continue")
                code_lines.append(f"            if date_obj:")
                if part == 'year':
                    code_lines.append(f"                new_row['{new_col_name}'] = str(date_obj.year)")
                elif part == 'month':
                    code_lines.append(f"                new_row['{new_col_name}'] = str(date_obj.month)")
                elif part == 'day':
                    code_lines.append(f"                new_row['{new_col_name}'] = str(date_obj.day)")
                elif part == 'weekday':
                    code_lines.append(f"                new_row['{new_col_name}'] = str(date_obj.weekday())")
                elif part == 'quarter':
                    code_lines.append(f"                new_row['{new_col_name}'] = str((date_obj.month - 1) // 3 + 1)")
                code_lines.append(f"            else:")
                code_lines.append(f"                new_row['{new_col_name}'] = ''")
            
            elif feature_type in ['text_length', 'text_words', 'text_case', 'text_digits', 'text_special']:
                code_lines.append(f"            text_value = str(row.get('{original_col}', ''))")
                if feature_type == 'text_length':
                    code_lines.append(f"            new_row['{new_col_name}'] = str(len(text_value))")
                elif feature_type == 'text_words':
                    code_lines.append(f"            new_row['{new_col_name}'] = str(len(text_value.split()))")
                elif feature_type == 'text_case':
                    code_lines.append(f"            new_row['{new_col_name}'] = str(sum(1 for c in text_value if c.isupper()))")
                elif feature_type == 'text_digits':
                    code_lines.append(f"            new_row['{new_col_name}'] = str(sum(1 for c in text_value if c.isdigit()))")
                elif feature_type == 'text_special':
                    code_lines.append(f"            new_row['{new_col_name}'] = str(sum(1 for c in text_value if not c.isalnum() and not c.isspace()))")
            
            code_lines.append(f"        except Exception as e:")
            code_lines.append(f"            print(f'Warning: Could not generate feature {new_col_name}: {{str(e)}}')")
            code_lines.append(f"            new_row['{new_col_name}'] = ''")
            code_lines.append("")
        
        code_lines.extend([
            "        result_data.append(new_row)",
            "    ",
            "    # Save enhanced data",
            "    if result_data:",
            "        fieldnames = result_data[0].keys()",
            "        with open(output_csv, 'w', newline='', encoding='utf-8') as file:",
            "            writer = csv.DictWriter(file, fieldnames=fieldnames)",
            "            writer.writeheader()",
            "            writer.writerows(result_data)",
            "    ",
            "    print(f'Enhanced dataset saved to {output_csv}')",
            "",
            "# Usage example:",
            "# apply_feature_transformations('input.csv', 'enhanced_output.csv')"
        ])
        
        return "\n".join(code_lines)


def create_sample_dataset():
    """Create a sample dataset for demonstration."""
    sample_data = [
        {
            'customer_id': '1',
            'age': '25',
            'income': '50000',
            'signup_date': '2020-01-15',
            'product_description': 'Premium product with advanced features',
            'rating': '4.5'
        },
        {
            'customer_id': '2',
            'age': '34',
            'income': '75000',
            'signup_date': '2020-03-22',
            'product_description': 'Standard product for daily use',
            'rating': '3.8'
        },
        {
            'customer_id': '3',
            'age': '28',
            'income': '60000',
            'signup_date': '2020-07-08',
            'product_description': 'Budget-friendly option',
            'rating': '4.2'
        },
        {
            'customer_id': '4',
            'age': '45',
            'income': '90000',
            'signup_date': '2021-01-12',
            'product_description': 'Enterprise solution with 24/7 support',
            'rating': '4.9'
        },
        {
            'customer_id': '5',
            'age': '31',
            'income': '55000',
            'signup_date': '2021-05-30',
            'product_description': 'Compact design for small spaces',
            'rating': '4.1'
        }
    ]
    
    return sample_data


def demo_feature_generation():
    """Demonstrate the feature generation process."""
    print("🚀 FeatGen - Automated Feature Generation Demo")
    print("=" * 50)
    
    # Initialize feature generator
    generator = SimpleFeatureGenerator()
    
    # Create sample data
    sample_data = create_sample_dataset()
    
    # Save sample data to CSV
    generator.save_csv(sample_data, 'sample_dataset.csv')
    print("✅ Sample dataset created: sample_dataset.csv")
    
    # Analyze column types
    column_types = generator.analyze_column_types(sample_data)
    print("\n📊 Column Types Detected:")
    for col, col_type in column_types.items():
        print(f"  {col}: {col_type}")
    
    # Suggest features
    print("\n🎯 Suggested Features:")
    suggestions = generator.suggest_features(sample_data)
    
    all_features = []
    for category, features in suggestions.items():
        if features:
            print(f"\n📈 {category.title()} Features:")
            for feature in features:
                print(f"  • {feature['name']}")
                print(f"    {feature['explanation']}")
                print(f"    Sample value: {feature['sample_value']}")
                all_features.append(feature)
    
    # Apply some selected features (first 3 of each type for demo)
    selected_features = all_features[:8]  # Select first 8 features
    print(f"\n⚙️ Applying {len(selected_features)} selected features...")
    
    enhanced_data = generator.apply_selected_features(sample_data, selected_features)
    
    # Save enhanced dataset
    generator.save_csv(enhanced_data, 'enhanced_dataset.csv')
    print("✅ Enhanced dataset saved: enhanced_dataset.csv")
    
    # Generate code snippet
    code_snippet = generator.generate_code_snippet(selected_features)
    with open('feature_transformations.py', 'w') as f:
        f.write(code_snippet)
    print("✅ Python code saved: feature_transformations.py")
    
    # Show summary
    print(f"\n📋 Summary:")
    print(f"  Original columns: {len(sample_data[0])}")
    print(f"  New columns: {len(enhanced_data[0]) - len(sample_data[0])}")
    print(f"  Total columns: {len(enhanced_data[0])}")
    
    print("\n🎉 Feature generation complete!")
    print("Files created:")
    print("  • sample_dataset.csv (original data)")
    print("  • enhanced_dataset.csv (with new features)")
    print("  • feature_transformations.py (reproducible code)")


if __name__ == "__main__":
    demo_feature_generation()