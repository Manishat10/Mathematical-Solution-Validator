import sympy as sp
import numpy as np

def parse_equation(eq_str):
    """
    Parses a string representing an equation like "x^2-5*x+6=0" into a SymPy Equation.
    Returns: sympy.Equality
    """
    eq_str = str(eq_str).replace('^', '**')
    if '=' in eq_str:
        left, right = eq_str.split('=')
        return sp.Eq(sp.sympify(left), sp.sympify(right))
    return sp.Eq(sp.sympify(eq_str), 0)

def parse_expression(expr_str):
    """Parses a string into a SymPy expression."""
    expr_str = str(expr_str).replace('^', '**')
    return sp.sympify(expr_str)

def parse_roots(roots_str):
    """Parses a comma-separated string of roots into a set of SymPy expressions."""
    if not roots_str:
        return set()
    return {parse_expression(r.strip()) for r in str(roots_str).split(',')}

def parse_matrix(matrix_str):
    """Parses a string representation of a matrix like "[[1,2],[3,4]]" into a numpy array."""
    import ast
    try:
        # safely evaluate the string representation of a list of lists using ast.literal_eval
        matrix_list = ast.literal_eval(str(matrix_str))
        return np.array(matrix_list, dtype=float)
    except Exception as e:
        raise ValueError(f"Could not parse matrix string: {matrix_str}. Error: {e}")
