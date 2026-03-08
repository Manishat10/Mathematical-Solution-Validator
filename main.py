import argparse
import pandas as pd
import sys
import os

from validators.equation_validator import validate_equation
from validators.derivative_validator import validate_derivative
from validators.integration_validator import validate_integration
from validators.matrix_validator import validate_matrix
from utils.report_generator import generate_report

def main():
    parser = argparse.ArgumentParser(description="Mathematical Solution Validator")
    parser.add_argument('--file', type=str, required=True, help="Path to the validation dataset (CSV)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.file):
        print(f"Error: Dataset file '{args.file}' not found.")
        sys.exit(1)
        
    try:
        df = pd.read_csv(args.file)
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        sys.exit(1)
        
    # Validate required columns
    required_columns = {'problem_type', 'problem', 'proposed_solution'}
    if not required_columns.issubset(set(df.columns)):
        print(f"Error: CSV file must contain columns: {', '.join(required_columns)}")
        sys.exit(1)
        
    results = []
    
    for _, row in df.iterrows():
        p_type = str(row['problem_type']).strip().lower()
        problem = str(row['problem'])
        proposed = str(row['proposed_solution'])
        
        if p_type == 'equation':
            res = validate_equation(problem, proposed)
        elif p_type == 'derivative':
            res = validate_derivative(problem, proposed)
        elif p_type == 'integration':
            res = validate_integration(problem, proposed)
        elif p_type == 'matrix':
            res = validate_matrix(problem, proposed)
        else:
            res = {
                'Problem Type': p_type,
                'Problem': problem,
                'Proposed Solution': proposed,
                'Correct Result': 'N/A',
                'Validation Status': f"ERROR: Unknown problem type '{p_type}'"
            }
            
        results.append(res)
        
    # generate report
    generate_report(results, output_file="validation_report.csv")

if __name__ == "__main__":
    main()
