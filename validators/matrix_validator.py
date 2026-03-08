from utils.parser import parse_matrix
import numpy as np

def validate_matrix(problem_str, proposed_solution_str):
    """
    Validates matrix determinant.
    Proposed solution should be a number.
    """
    try:
        matrix = parse_matrix(problem_str)
        proposed_det = float(proposed_solution_str)
        
        correct_det = np.linalg.det(matrix)
        
        # check float equality with tolerance
        is_valid = np.isclose(proposed_det, correct_det)
        
        return {
            'Problem Type': 'matrix',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            # Format to drop decimal if integer
            'Correct Result': str(int(round(correct_det))) if np.isclose(correct_det, round(correct_det)) else str(round(correct_det, 4)),
            'Validation Status': 'VALID' if is_valid else 'INVALID'
        }
    except Exception as e:
        return {
            'Problem Type': 'matrix',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            'Correct Result': f"Error: {e}",
            'Validation Status': 'ERROR'
        }
