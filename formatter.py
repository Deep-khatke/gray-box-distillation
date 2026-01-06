import sympy
from sympy import symbols, sympify, simplify

class FormulaFormatter:
    def __init__(self):
        # We define generic variables X0 to X10 to map standard inputs
        self.vars = symbols('X0:10') # Creates X0, X1, X2... X9
    
    def clean(self, raw_formula):
        """
        Converts 'add(mul(X0, X0), sin(X1))' -> 'X0**2 + sin(X1)'
        """
        # 1. Replace gplearn function names with SymPy standard names
        # 'add' -> '+', 'mul' -> '*', etc. happens automatically if we parse correctly.
        # But gplearn outputs functional form "add(a, b)", Sympy needs a tweak or direct parsing.
        
        # A simple string replacement map to help SymPy understand the functions
        replacements = {
            'add': 'Add',
            'sub': 'Sub', 
            'mul': 'Mul',
            'div': 'Div',
            'sin': 'sin',
            'cos': 'cos',
            'log': 'log',
            'sub': 'Add', # Sympy handles subtraction as adding a negative, but let's try direct sympify
        }
        
        # NOTE: gplearn output is actually valid Python syntax if we define the functions!
        # Let's execute it safely into a SymPy expression.
        
        locals_map = {
            'add': lambda x, y: x + y,
            'sub': lambda x, y: x - y,
            'mul': lambda x, y: x * y,
            'div': lambda x, y: x / y,
            'sin': sympy.sin,
            'cos': sympy.cos,
            'log': sympy.log,
            'X0': sympy.Symbol('x'), # Let's rename X0 to x for readability
            'X1': sympy.Symbol('y'), # Let's rename X1 to y
            'X2': sympy.Symbol('z')
        }
        
        try:
            # We convert the string directly into a math expression
            expr = sympify(raw_formula, locals=locals_map)
            
            # Simplify it (e.g., x + x becomes 2x)
            clean_expr = simplify(expr)
            
            return clean_expr
            
        except Exception as e:
            return f"Error parsing formula: {e}"

# --- TEST ---
if __name__ == "__main__":
    raw = "add(sin(X1), mul(X0, X0))" # This is what your Extractor found
    
    formatter = FormulaFormatter()
    pretty = formatter.clean(raw)
    
    print("Raw:", raw)
    print("Pretty:", pretty)
    print("Latex (for Website):", sympy.latex(pretty))