import csv
import datetime
import math
import re

def apply_feature_transformations(input_csv, output_csv):
    """Apply the selected feature transformations to CSV data."""
    
    # Load data
    data = []
    with open(input_csv, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    
    # Apply transformations
    result_data = []
    for row in data:
        new_row = row.copy()

        # Squared version of customer_id to capture non-linear relationships
        try:
            value = float(row.get('customer_id', 0))
            new_row['customer_id_squared'] = str(value ** 2)
        except Exception as e:
            print(f'Warning: Could not generate feature customer_id_squared: {str(e)}')
            new_row['customer_id_squared'] = ''

        # Cubed version of customer_id for higher-order non-linear patterns
        try:
            value = float(row.get('customer_id', 0))
            new_row['customer_id_cubed'] = str(value ** 3)
        except Exception as e:
            print(f'Warning: Could not generate feature customer_id_cubed: {str(e)}')
            new_row['customer_id_cubed'] = ''

        # Natural logarithm of customer_id to handle skewed distributions
        try:
            value = float(row.get('customer_id', 1))
            if value > 0:
                new_row['customer_id_log'] = str(math.log(value))
            else:
                new_row['customer_id_log'] = ''
        except Exception as e:
            print(f'Warning: Could not generate feature customer_id_log: {str(e)}')
            new_row['customer_id_log'] = ''

        # Square root of customer_id to reduce the impact of outliers
        try:
            value = float(row.get('customer_id', 0))
            if value >= 0:
                new_row['customer_id_sqrt'] = str(math.sqrt(value))
            else:
                new_row['customer_id_sqrt'] = ''
        except Exception as e:
            print(f'Warning: Could not generate feature customer_id_sqrt: {str(e)}')
            new_row['customer_id_sqrt'] = ''

        # Squared version of age to capture non-linear relationships
        try:
            value = float(row.get('age', 0))
            new_row['age_squared'] = str(value ** 2)
        except Exception as e:
            print(f'Warning: Could not generate feature age_squared: {str(e)}')
            new_row['age_squared'] = ''

        # Cubed version of age for higher-order non-linear patterns
        try:
            value = float(row.get('age', 0))
            new_row['age_cubed'] = str(value ** 3)
        except Exception as e:
            print(f'Warning: Could not generate feature age_cubed: {str(e)}')
            new_row['age_cubed'] = ''

        # Natural logarithm of age to handle skewed distributions
        try:
            value = float(row.get('age', 1))
            if value > 0:
                new_row['age_log'] = str(math.log(value))
            else:
                new_row['age_log'] = ''
        except Exception as e:
            print(f'Warning: Could not generate feature age_log: {str(e)}')
            new_row['age_log'] = ''

        # Square root of age to reduce the impact of outliers
        try:
            value = float(row.get('age', 0))
            if value >= 0:
                new_row['age_sqrt'] = str(math.sqrt(value))
            else:
                new_row['age_sqrt'] = ''
        except Exception as e:
            print(f'Warning: Could not generate feature age_sqrt: {str(e)}')
            new_row['age_sqrt'] = ''

        result_data.append(new_row)
    
    # Save enhanced data
    if result_data:
        fieldnames = result_data[0].keys()
        with open(output_csv, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(result_data)
    
    print(f'Enhanced dataset saved to {output_csv}')

# Usage example:
# apply_feature_transformations('input.csv', 'enhanced_output.csv')