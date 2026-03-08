from utils.parser import parse_equation, parse_roots
import sympy as sp

def validate_equation(problem_str, proposed_solution_str):
    """
    Validates an algebraic equation.
    Returns structured result.
    """
    try:
        eq = parse_equation(problem_str)
        proposed_roots = parse_roots(proposed_solution_str)
        
        # solve equation
        if not isinstance(eq, sp.Equality):
            eq = sp.Eq(eq, 0)
            
        correct_roots_list = sp.solve(eq)
        correct_roots = set(correct_roots_list)
        
        is_valid = (proposed_roots == correct_roots)
        
        correct_str = ",".join(str(r) for r in correct_roots_list)
        return {
            'Problem Type': 'equation',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            'Correct Result': correct_str,
            'Validation Status': 'VALID' if is_valid else 'INVALID'
        }
    except Exception as e:
        return {
            'Problem Type': 'equation',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            'Correct Result': f"Error: {e}",
            'Validation Status': 'ERROR'
        }
