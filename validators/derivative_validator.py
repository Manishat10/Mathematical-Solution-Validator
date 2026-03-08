from utils.parser import parse_expression
import sympy as sp

def validate_derivative(problem_str, proposed_solution_str):
    """
    Validates a derivative.
    Assumes derivative is with respect to 'x'.
    """
    try:
        expr = parse_expression(problem_str)
        proposed_deriv = parse_expression(proposed_solution_str)
        
        # find variable, default to x
        free_symbols = expr.free_symbols
        x = sp.Symbol('x')
        if free_symbols:
            # take first symbol
            var = list(free_symbols)[0]
        else:
            var = x
            
        correct_deriv = sp.diff(expr, var)
        
        # check equivalence by simplifying the difference
        diff_expr = sp.simplify(correct_deriv - proposed_deriv)
        is_valid = (diff_expr == 0)
        
        return {
            'Problem Type': 'derivative',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            'Correct Result': str(correct_deriv),
            'Validation Status': 'VALID' if is_valid else 'INVALID'
        }
    except Exception as e:
        return {
            'Problem Type': 'derivative',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            'Correct Result': f"Error: {e}",
            'Validation Status': 'ERROR'
        }
