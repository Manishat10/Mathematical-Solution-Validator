from utils.parser import parse_expression
import sympy as sp

def validate_integration(problem_str, proposed_solution_str):
    """
    Validates an indefinite integral.
    Process: Differentiate the proposed integral and check if it equals the original function.
    """
    try:
        expr = parse_expression(problem_str)
        proposed_int = parse_expression(proposed_solution_str)
        
        # find variable
        free_symbols = expr.free_symbols
        x = sp.Symbol('x')
        if free_symbols:
            var = list(free_symbols)[0]
        else:
            var = sp.Symbol('x')
            
        # differentiate proposed integral
        differentiated_proposed = sp.diff(proposed_int, var)
        
        diff_expr = sp.simplify(expr - differentiated_proposed)
        is_valid = (diff_expr == 0)
        
        # for presentation, just show the proposed solution or the actual integral
        # the user prompt says: Correct Result should match the actual integration (approx) or simply the original
        # Let's compute actual symbolic integral for reference
        correct_int = sp.integrate(expr, var)
        
        return {
            'Problem Type': 'integration',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            'Correct Result': str(correct_int),
            'Validation Status': 'VALID' if is_valid else 'INVALID'
        }
    except Exception as e:
        return {
            'Problem Type': 'integration',
            'Problem': problem_str,
            'Proposed Solution': proposed_solution_str,
            'Correct Result': f"Error: {e}",
            'Validation Status': 'ERROR'
        }
