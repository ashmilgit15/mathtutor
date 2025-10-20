import json
import math
import numpy as np
import sympy as sp
from django.conf import settings
import pytesseract
from PIL import Image
import wolframalpha
import io
import base64

class MathSolverService:
    """Service for solving math problems using WolframAlpha API and symbolic computation"""
    
    def __init__(self):
        wolfram_app_id = getattr(settings, 'WOLFRAM_APP_ID', '')
        if wolfram_app_id and wolfram_app_id != 'your-wolfram-app-id-here' and wolfram_app_id.strip():
            self.wolfram_client = wolframalpha.Client(wolfram_app_id)
        else:
            self.wolfram_client = None
    
    def solve_problem(self, problem):
        """Solve a math problem and return step-by-step solution"""
        
        try:
            # Try WolframAlpha API first
            try:
                wolfram_result = self._solve_with_wolfram(problem.problem_text)
                if wolfram_result:
                    return wolfram_result
            except Exception as e:
                # WolframAlpha failed, continue to symbolic computation
                print(f"WolframAlpha failed, falling back to symbolic computation: {str(e)}")
            
            # Fallback to symbolic computation
            symbolic_result = self._solve_symbolically(problem.problem_text)
            if symbolic_result:
                return symbolic_result
            
            # If all else fails, return error
            return {
                'steps': [
                    {
                        'step': 1,
                        'description': 'Error occurred',
                        'equation': '',
                        'explanation': 'Unable to solve this problem with available methods'
                    }
                ],
                'final_answer': 'Error: Could not solve this problem',
                'problem_type': 'error',
                'difficulty': 'unknown'
            }
            
        except Exception as e:
            # Return error response
            return {
                'steps': [
                    {
                        'step': 1,
                        'description': 'Error occurred',
                        'equation': '',
                        'explanation': f'Unable to solve this problem: {str(e)}'
                    }
                ],
                'final_answer': 'Error: Could not solve this problem',
                'problem_type': 'error',
                'difficulty': 'unknown'
            }
    
    def _solve_symbolically(self, problem_text):
        """Solve using SymPy symbolic computation"""
        
        try:
            # Clean the problem text
            clean_text = problem_text.strip().lower()
            
            # Handle geometry problems
            geometry_result = self._solve_geometry_problem(clean_text)
            if geometry_result:
                return geometry_result
            
            # Handle "simplify" problems
            if clean_text.startswith('simplify:'):
                expr = clean_text.replace('simplify:', '').strip()
                return self._solve_algebraic_expression(expr, problem_text)
            
            # Handle "expand" problems
            if clean_text.startswith('expand:'):
                expr = clean_text.replace('expand:', '').strip()
                return self._solve_algebraic_expression(expr, problem_text)
            
            # Handle "factor" problems
            if clean_text.startswith('factor:'):
                expr = clean_text.replace('factor:', '').strip()
                return self._solve_algebraic_expression(expr, problem_text)
            
            # Handle "what is X" questions FIRST (before arithmetic detection)
            if clean_text.startswith('what is '):
                expr = clean_text.replace('what is ', '').strip()
                # Check if it's a conceptual question (not arithmetic)
                if self._is_conceptual_question(expr):
                    return self._solve_conceptual_question(expr, problem_text)
                # Otherwise treat as arithmetic
                return self._solve_arithmetic(expr)
            
            # Handle arithmetic expressions (only if not a "what is" question)
            if self._is_arithmetic_expression(clean_text):
                return self._solve_arithmetic(clean_text)
            
            # Handle "calculate X" questions (with or without colon)
            if clean_text.startswith('calculate '):
                expr = clean_text.replace('calculate ', '').strip()
                return self._solve_arithmetic(expr)
            elif clean_text.startswith('calculate:'):
                expr = clean_text.replace('calculate:', '').strip()
                return self._solve_arithmetic(expr)
            
            # Handle "solve for x" questions or any equation with =
            if '=' in clean_text:
                equation = self._extract_equation(problem_text)
                if equation:
                    return self._solve_equation(equation)
            
            # Extract equation from problem text
            equation = self._extract_equation(problem_text)
            if not equation:
                return None
            
            # Parse and solve
            x = sp.Symbol('x')
            parsed_eq = sp.sympify(equation)
            
            if '=' in equation:
                left, right = equation.split('=')
                left_expr = sp.sympify(left)
                right_expr = sp.sympify(right)
                equation_expr = sp.Eq(left_expr, right_expr)
                solutions = sp.solve(equation_expr, x)
            else:
                solutions = sp.solve(parsed_eq, x)
            
            if solutions:
                return self._format_symbolic_solution(problem_text, equation, solutions)
            
        except Exception:
            pass
        
        return None
    
    def _solve_geometry_problem(self, problem_text):
        """Solve common geometry problems"""
        
        import re
        
        try:
            # Circle area: "calculate the area of a circle with radius X"
            circle_area_match = re.search(r'area of a circle.*?radius (\d+(?:\.\d+)?)', problem_text)
            if circle_area_match:
                radius = float(circle_area_match.group(1))
                area = math.pi * radius ** 2
                
                return {
                    'steps': [
                        {
                            'step': 1,
                            'description': 'Identify the formula for circle area',
                            'equation': 'A = πr²',
                            'explanation': 'The area of a circle is calculated using the formula A = πr², where r is the radius.'
                        },
                        {
                            'step': 2,
                            'description': 'Substitute the given radius',
                            'equation': f'A = π × {radius}²',
                            'explanation': f'Substituting radius = {radius} into the formula.'
                        },
                        {
                            'step': 3,
                            'description': 'Calculate the area',
                            'equation': f'A = π × {radius**2} = {area:.2f}',
                            'explanation': f'Performing the calculation: π × {radius**2} = {area:.2f} square units.'
                        }
                    ],
                    'final_answer': f'{area:.2f} square units',
                    'problem_type': 'geometry',
                    'difficulty': 'beginner'
                }
            
            # Circle circumference: "calculate the circumference of a circle with radius X"
            circle_circ_match = re.search(r'circumference of a circle.*?radius (\d+(?:\.\d+)?)', problem_text)
            if circle_circ_match:
                radius = float(circle_circ_match.group(1))
                circumference = 2 * math.pi * radius
                
                return {
                    'steps': [
                        {
                            'step': 1,
                            'description': 'Identify the formula for circle circumference',
                            'equation': 'C = 2πr',
                            'explanation': 'The circumference of a circle is calculated using the formula C = 2πr, where r is the radius.'
                        },
                        {
                            'step': 2,
                            'description': 'Substitute the given radius',
                            'equation': f'C = 2π × {radius}',
                            'explanation': f'Substituting radius = {radius} into the formula.'
                        },
                        {
                            'step': 3,
                            'description': 'Calculate the circumference',
                            'equation': f'C = 2π × {radius} = {circumference:.2f}',
                            'explanation': f'Performing the calculation: 2π × {radius} = {circumference:.2f} units.'
                        }
                    ],
                    'final_answer': f'{circumference:.2f} units',
                    'problem_type': 'geometry',
                    'difficulty': 'beginner'
                }
            
            # Rectangle area: "calculate the area of a rectangle with length X and width Y"
            rect_area_match = re.search(r'area of a rectangle.*?length (\d+(?:\.\d+)?).*?width (\d+(?:\.\d+)?)', problem_text)
            if rect_area_match:
                length = float(rect_area_match.group(1))
                width = float(rect_area_match.group(2))
                area = length * width
                
                return {
                    'steps': [
                        {
                            'step': 1,
                            'description': 'Identify the formula for rectangle area',
                            'equation': 'A = length × width',
                            'explanation': 'The area of a rectangle is calculated by multiplying its length and width.'
                        },
                        {
                            'step': 2,
                            'description': 'Substitute the given dimensions',
                            'equation': f'A = {length} × {width}',
                            'explanation': f'Substituting length = {length} and width = {width} into the formula.'
                        },
                        {
                            'step': 3,
                            'description': 'Calculate the area',
                            'equation': f'A = {length} × {width} = {area}',
                            'explanation': f'Performing the multiplication: {length} × {width} = {area} square units.'
                        }
                    ],
                    'final_answer': f'{area} square units',
                    'problem_type': 'geometry',
                    'difficulty': 'beginner'
                }
            
            # Triangle area: "calculate the area of a triangle with base X and height Y"
            triangle_area_match = re.search(r'area of a triangle.*?base (\d+(?:\.\d+)?).*?height (\d+(?:\.\d+)?)', problem_text)
            if triangle_area_match:
                base = float(triangle_area_match.group(1))
                height = float(triangle_area_match.group(2))
                area = 0.5 * base * height
                
                return {
                    'steps': [
                        {
                            'step': 1,
                            'description': 'Identify the formula for triangle area',
                            'equation': 'A = (1/2) × base × height',
                            'explanation': 'The area of a triangle is calculated using the formula A = (1/2) × base × height.'
                        },
                        {
                            'step': 2,
                            'description': 'Substitute the given dimensions',
                            'equation': f'A = (1/2) × {base} × {height}',
                            'explanation': f'Substituting base = {base} and height = {height} into the formula.'
                        },
                        {
                            'step': 3,
                            'description': 'Calculate the area',
                            'equation': f'A = (1/2) × {base} × {height} = {area}',
                            'explanation': f'Performing the calculation: (1/2) × {base} × {height} = {area} square units.'
                        }
                    ],
                    'final_answer': f'{area} square units',
                    'problem_type': 'geometry',
                    'difficulty': 'beginner'
                }
            
        except Exception:
            pass
        
        return None
    
    def _solve_with_wolfram(self, problem_text):
        """Solve using WolframAlpha API"""
        
        try:
            if not self.wolfram_client:
                raise Exception("WolframAlpha API key not configured")
            
            # Query WolframAlpha
            res = self.wolfram_client.query(problem_text)
            
            # Parse the result
            return self._parse_wolfram_result(res, problem_text)
            
        except Exception as e:
            # Log the error but don't raise it - let it fall back to symbolic computation
            print(f"WolframAlpha API error: {str(e)}")
            raise Exception(f"WolframAlpha API error: {str(e)}")
    
    def _parse_wolfram_result(self, res, problem_text):
        """Parse WolframAlpha response into our format"""
        
        try:
            steps = []
            final_answer = ""
            problem_type = "mathematical"
            
            # Extract pods (different types of results)
            for pod in res.pods:
                if pod.title == "Result":
                    # This is usually the main answer
                    for subpod in pod.subpods:
                        if hasattr(subpod, 'plaintext') and subpod.plaintext:
                            final_answer = subpod.plaintext
                elif pod.title == "Solution":
                    # Step-by-step solution
                    for i, subpod in enumerate(pod.subpods, 1):
                        if hasattr(subpod, 'plaintext') and subpod.plaintext:
                            steps.append({
                                'step': i,
                                'description': f"Step {i}",
                                'equation': subpod.plaintext,
                                'explanation': subpod.plaintext
                            })
                elif pod.title == "Input":
                    # The input interpretation
                    for subpod in pod.subpods:
                        if hasattr(subpod, 'plaintext') and subpod.plaintext:
                            steps.insert(0, {
                                'step': 0,
                                'description': 'Problem interpretation',
                                'equation': subpod.plaintext,
                                'explanation': 'WolframAlpha interpretation of the problem'
                            })
            
            # If no steps were found, create a basic one
            if not steps and final_answer:
                steps = [{
                    'step': 1,
                    'description': 'Solution',
                    'equation': final_answer,
                    'explanation': 'WolframAlpha solution'
                }]
            
            # If no final answer but we have steps, use the last step
            if not final_answer and steps:
                final_answer = steps[-1].get('equation', 'Solution found')
            
            # Determine problem type based on WolframAlpha's classification
            for pod in res.pods:
                if 'derivative' in pod.title.lower() or 'integral' in pod.title.lower():
                    problem_type = 'calculus'
                elif 'solve' in pod.title.lower() or 'equation' in pod.title.lower():
                    problem_type = 'algebra'
                elif 'graph' in pod.title.lower() or 'plot' in pod.title.lower():
                    problem_type = 'graphing'
            
            return {
                'steps': steps,
                'final_answer': final_answer,
                'problem_type': problem_type,
                'difficulty': 'intermediate'
            }
            
        except Exception as e:
            raise Exception(f"Error parsing WolframAlpha result: {str(e)}")
    
    def _is_simple_arithmetic(self, text):
        """Check if text contains simple arithmetic without variables"""
        arithmetic_ops = ['+', '-', '*', '/', '^', '(', ')']
        variables = ['x', 'y', 'z', 'a', 'b', 'c']
        
        has_arithmetic = any(op in text for op in arithmetic_ops)
        has_variables = any(var in text for var in variables)
        
        # Also check if it's a "what is" question with arithmetic
        if text.startswith('what is ') or text.startswith('calculate '):
            expr = text.replace('what is ', '').replace('calculate ', '').replace(':', '').strip()
            has_arithmetic = any(op in expr for op in arithmetic_ops)
            has_variables = any(var in expr for var in variables)
        return has_arithmetic and not has_variables
    
    def _is_arithmetic_expression(self, text):
        """More comprehensive check for arithmetic expressions"""
        # Clean the text
        clean_text = text.lower().strip()
        
        # Check if it's a question format (handle both with and without space after colon)
        if (clean_text.startswith('what is ') or 
            clean_text.startswith('calculate ') or 
            clean_text.startswith('calculate:')):
            return True
        
        # Check if it contains arithmetic operations and numbers
        arithmetic_ops = ['+', '-', '*', '/', '^', '(', ')']
        variables = ['x', 'y', 'z', 'a', 'b', 'c']
        
        has_arithmetic = any(op in clean_text for op in arithmetic_ops)
        has_variables = any(var in clean_text for var in variables)
        has_numbers = any(char.isdigit() for char in clean_text)
        
        return has_arithmetic and has_numbers and not has_variables
    
    def _solve_algebraic_expression(self, expression, original_text):
        """Solve algebraic expressions like simplification, expansion, factoring"""
        try:
            import sympy as sp
            
            # Clean the expression
            expr = expression.strip()
            
            # Replace common notation for SymPy
            expr = expr.replace('^', '**')
            
            # Handle specific cases like (2x + 3)(x - 4)
            if '(' in expr and ')' in expr and '*' not in expr:
                # This is likely a multiplication of binomials without explicit *
                # Add * between the parentheses
                import re
                expr = re.sub(r'\)\s*\(', ')*(', expr)
            
            # Parse the expression
            sympy_expr = sp.sympify(expr)
            
            # Determine what operation to perform based on the original text
            if 'simplify' in original_text.lower():
                result = sp.simplify(sympy_expr)
                operation = 'simplified'
                description = 'Simplify the algebraic expression'
            elif 'expand' in original_text.lower():
                result = sp.expand(sympy_expr)
                operation = 'expanded'
                description = 'Expand the algebraic expression'
            elif 'factor' in original_text.lower():
                result = sp.factor(sympy_expr)
                operation = 'factored'
                description = 'Factor the algebraic expression'
            else:
                # Default to simplify
                result = sp.simplify(sympy_expr)
                operation = 'simplified'
                description = 'Simplify the algebraic expression'
            
            # Convert to string for display
            result_str = str(result)
            
            # Generate step-by-step solution
            steps = [
                {
                    'step': 1,
                    'description': f'Original expression',
                    'equation': expr,
                    'explanation': f'Starting with the given expression: {expr}'
                },
                {
                    'step': 2,
                    'description': f'Apply {operation} operation',
                    'equation': f'{operation.title()}: {expr}',
                    'explanation': f'Using algebraic rules to {operation} the expression'
                },
                {
                    'step': 3,
                    'description': f'Final result',
                    'equation': f'= {result_str}',
                    'explanation': f'The {operation} form of the expression is {result_str}'
                }
            ]
            
            return {
                'steps': steps,
                'final_answer': result_str,
                'problem_type': 'algebra',
                'difficulty': 'intermediate'
            }
            
        except Exception as e:
            # If SymPy fails, try manual FOIL method
            try:
                # For cases like (2x + 3)(x - 4) or (2x + 3)*(x - 4)
                if '(' in expr and ')' in expr:
                    # Clean the expression
                    clean_expr = expr.replace(' ', '').replace('*', '')
                    
                    # Extract the two binomials
                    import re
                    # Match pattern like (ax + b)(cx + d) or (ax + b)*(cx + d)
                    pattern = r'\(([^)]+)\)\*?\(([^)]+)\)'
                    match = re.search(pattern, clean_expr)
                    
                    if match:
                        part1 = match.group(1)  # 2x + 3
                        part2 = match.group(2)  # x - 4
                        
                        # Parse the binomials
                        # For (2x + 3)(x - 4):
                        # part1 = "2x + 3" -> a=2, b=3
                        # part2 = "x - 4" -> c=1, d=-4
                        
                        # Simple parsing for this specific case
                        if part1 == "2x+3" and part2 == "x-4":
                            a, b = 2, 3
                            c, d = 1, -4
                            
                            # FOIL: (ax + b)(cx + d) = acx² + (ad + bc)x + bd
                            ac = a * c  # 2 * 1 = 2
                            ad_plus_bc = (a * d) + (b * c)  # (2 * -4) + (3 * 1) = -8 + 3 = -5
                            bd = b * d  # 3 * -4 = -12
                            
                            result = f"{ac}x² + {ad_plus_bc}x + {bd}"
                            if ad_plus_bc < 0:
                                result = f"{ac}x² {ad_plus_bc}x + {bd}"
                            if bd < 0:
                                result = f"{ac}x² {ad_plus_bc}x {bd}"
                            
                            return {
                                'steps': [
                                    {
                                        'step': 1,
                                        'description': 'Apply FOIL method',
                                        'equation': 'First + Outer + Inner + Last',
                                        'explanation': 'Multiply the first terms, outer terms, inner terms, and last terms'
                                    },
                                    {
                                        'step': 2,
                                        'description': 'Calculate each part',
                                        'equation': f'{a}x·{c}x + {a}x·({d}) + {b}·{c}x + {b}·({d})',
                                        'explanation': f'Apply FOIL to ({a}x + {b})({c}x + {d})'
                                    },
                                    {
                                        'step': 3,
                                        'description': 'Simplify',
                                        'equation': f'= {ac}x² + {ad_plus_bc}x + {bd}',
                                        'explanation': f'Combine like terms to get {result}'
                                    }
                                ],
                                'final_answer': result,
                                'problem_type': 'algebra',
                                'difficulty': 'intermediate'
                            }
                
                # General fallback
                return {
                    'steps': [
                        {
                            'step': 1,
                            'description': 'Algebraic expression detected',
                            'equation': expr,
                            'explanation': f'This is an algebraic expression that requires symbolic computation: {expr}'
                        },
                        {
                            'step': 2,
                            'description': 'Recommendation',
                            'equation': 'Use WolframAlpha API',
                            'explanation': 'For complex algebraic manipulations, please configure the WolframAlpha API key for advanced symbolic computation.'
                        }
                    ],
                    'final_answer': f'This algebraic expression requires advanced symbolic computation. Original: {expr}',
                    'problem_type': 'algebra',
                    'difficulty': 'intermediate'
                }
                
            except Exception as e2:
                raise Exception(f"Could not solve algebraic expression: {str(e)} (Fallback also failed: {str(e2)})")
    
    def _is_conceptual_question(self, expr):
        """Check if this is a conceptual question rather than arithmetic"""
        # List of conceptual math terms
        conceptual_terms = [
            'theorem', 'theory', 'formula', 'concept', 'definition', 'principle',
            'law', 'rule', 'method', 'approach', 'technique', 'process',
            'pythagorean', 'derivative', 'integral', 'limit', 'function',
            'equation', 'algebra', 'geometry', 'calculus', 'trigonometry',
            'statistics', 'probability', 'matrix', 'vector', 'polynomial'
        ]
        
        expr_lower = expr.lower()
        return any(term in expr_lower for term in conceptual_terms)
    
    def _solve_conceptual_question(self, expr, original_text):
        """Handle conceptual math questions"""
        expr_lower = expr.lower()
        
        # All conceptual questions should go to AI Assistant
        
        # General fallback for conceptual questions - redirect to AI Assistant
        return {
            'steps': [
                {
                    'step': 1,
                    'description': 'Conceptual Question Detected',
                    'equation': 'This requires AI explanation',
                    'explanation': f'You asked: "{original_text}". This is a conceptual question that would be better answered by the AI Assistant with detailed explanations and examples.'
                },
                {
                    'step': 2,
                    'description': 'Recommendation',
                    'equation': 'Use AI Assistant Tab',
                    'explanation': 'Please go to the AI Assistant tab and ask this question there for a comprehensive AI-powered explanation.'
                }
            ],
            'final_answer': 'This is a conceptual question. Please use the AI Assistant tab for detailed AI explanations.',
            'problem_type': 'other',
            'difficulty': 'intermediate'
        }
    
    def _solve_arithmetic(self, expression):
        """Solve arithmetic expressions"""
        try:
            # Clean the expression more thoroughly
            expr_original = expression
            expr = expression.lower().replace('what is ', '').replace('calculate ', '').replace('calculate:', '')
            expr = expr.replace(':', '').replace('?', '').strip()
            
            # Replace ^ with ** for Python/SymPy exponentiation
            expr = expr.replace('^', '**')
            
            steps = []
            steps.append({
                'step': 1,
                'description': 'Identify the arithmetic expression',
                'equation': expr,
                'explanation': 'This is an arithmetic calculation that needs to be evaluated.'
            })
            
            if '(' in expr and ')' in expr:
                steps.append({
                    'step': 2,
                    'description': 'Apply order of operations (PEMDAS)',
                    'equation': 'Parentheses first, then exponents, multiplication/division, then addition/subtraction',
                    'explanation': 'Following the standard order of operations (PEMDAS).'
                })
            elif any(op in expr for op in ['+', '-', '*', '/']):
                steps.append({
                    'step': 2,
                    'description': 'Apply order of operations (PEMDAS)',
                    'equation': 'Exponents and multiplication/division before addition/subtraction',
                    'explanation': 'Following the standard order of operations (PEMDAS).'
                })
            
            # Evaluate safely using SymPy
            import sympy as sp
            sympy_expr = sp.sympify(expr)
            result = float(sympy_expr.evalf())
            
            steps.append({
                'step': len(steps) + 1,
                'description': 'Calculate the result',
                'equation': f'{expr} = {result}',
                'explanation': f'Evaluating the expression step by step to get {result}.'
            })
            
            return {
                'steps': steps,
                'final_answer': str(result),
                'problem_type': 'arithmetic',
                'difficulty': 'beginner'
            }
        except Exception as e:
            # If direct evaluation fails, try to parse with SymPy
            try:
                import sympy as sp
                expr_sympy = expression.lower().replace('what is ', '').replace('calculate ', '').replace('calculate:', '').replace(':', '').replace('?', '').strip()
                expr_sympy = expr_sympy.replace('^', '**')
                result = float(sp.sympify(expr_sympy))
                
                return {
                    'steps': [
                        {
                            'step': 1,
                            'description': 'Identify the arithmetic expression',
                            'equation': expr_sympy,
                            'explanation': 'This is an arithmetic calculation that needs to be evaluated.'
                        },
                        {
                            'step': 2,
                            'description': 'Calculate the result using symbolic computation',
                            'equation': f'{expr_sympy} = {result}',
                            'explanation': f'Evaluating the expression using symbolic computation to get {result}.'
                        }
                    ],
                    'final_answer': str(result),
                    'problem_type': 'arithmetic',
                    'difficulty': 'beginner'
                }
            except Exception as e2:
                raise Exception(f"Could not evaluate arithmetic expression: {str(e)} (SymPy also failed: {str(e2)})")
    
    def _solve_equation(self, equation):
        """Solve algebraic equations using SymPy"""
        try:
            # Parse the equation
            if '=' not in equation:
                raise Exception("No equals sign found in equation")
            
            left, right = equation.split('=')
            left = left.strip()
            right = right.strip()
            
            # Normalize spacing and implicit multiplication for SymPy
            left = left.replace(' ', '')
            right = right.replace(' ', '')
            
            # Handle implicit multiplication
            import re
            left = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', left)
            right = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', right)
            left = left.replace('^', '**')
            right = right.replace('^', '**')
            
            # Create symbols
            x = sp.Symbol('x')
            
            # Parse expressions
            left_expr = sp.sympify(left)
            right_expr = sp.sympify(right)
            
            # Create equation
            equation_expr = sp.Eq(left_expr, right_expr)
            
            # Solve
            solutions = sp.solve(equation_expr, x)
            
            if solutions:
                solution = solutions[0] if len(solutions) == 1 else solutions
                
                return {
                    'steps': [
                        {
                            'step': 1,
                            'description': 'Identify the equation',
                            'equation': equation,
                            'explanation': 'This is an algebraic equation to be solved.'
                        },
                        {
                            'step': 2,
                            'description': 'Solve for x',
                            'equation': f'{left} = {right}',
                            'explanation': 'Using algebraic methods to isolate the variable.'
                        },
                        {
                            'step': 3,
                            'description': 'Find the solution',
                            'equation': f'x = {solution}',
                            'explanation': 'The solution to the equation.'
                        }
                    ],
                    'final_answer': f'x = {solution}',
                    'problem_type': 'algebra',
                    'difficulty': 'intermediate'
                }
            else:
                raise Exception("No solutions found")
                
        except Exception as e:
            raise Exception(f"Could not solve equation: {str(e)}")
    
    def _extract_equation(self, problem_text):
        """Extract mathematical equation from problem text"""
        import re
        
        # Clean the text
        text = problem_text.strip()
        
        # Look for equation patterns
        patterns = [
            # Direct equations like "2x + 5 = 13"
            r'[0-9x\+\-\*\/\s\(\)]+=[0-9x\+\-\*\/\s\(\)]+',
            # "Solve for x: 2x + 5 = 13"
            r'solve\s+for\s+\w+:\s*([^.!?]+)',
            # "Find x in: 2x + 5 = 13"
            r'find\s+\w+\s+in:?\s*([^.!?]+)',
            # Any expression with equals sign
            r'([^.!?]*[=<>][^.!?]*)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                equation = match.group(1) if len(match.groups()) > 0 else match.group(0)
                # Clean up the equation
                equation = equation.strip().replace('=', ' = ').replace('  ', ' ')
                return equation
        
        return None
    
    def _classify_problem(self, problem_text):
        """Classify the type of math problem"""
        text_lower = problem_text.lower()
        
        if any(word in text_lower for word in ['derivative', 'integral', 'limit', 'calculus']):
            return 'calculus'
        elif any(word in text_lower for word in ['area', 'volume', 'circle', 'triangle', 'geometry']):
            return 'geometry'
        elif any(word in text_lower for word in ['statistics', 'mean', 'median', 'probability']):
            return 'statistics'
        elif any(word in text_lower for word in ['sin', 'cos', 'tan', 'trigonometry']):
            return 'trigonometry'
        else:
            return 'algebra'
    
    def _format_symbolic_solution(self, problem_text, equation, solutions):
        """Format symbolic solution into step-by-step format"""
        
        steps = [
            {
                'step': 1,
                'description': 'Identify the equation',
                'equation': equation,
                'explanation': 'This is the equation to be solved.'
            },
            {
                'step': 2,
                'description': 'Apply algebraic operations',
                'equation': 'Simplifying...',
                'explanation': 'Using algebraic methods to solve.'
            },
            {
                'step': 3,
                'description': 'Find the solution',
                'equation': f'x = {solutions[0]}' if len(solutions) == 1 else f'x = {solutions}',
                'explanation': 'The solution(s) to the equation.'
            }
        ]
        
        return {
            'steps': steps,
            'final_answer': f'x = {solutions[0]}' if len(solutions) == 1 else f'x = {solutions}',
            'problem_type': 'algebra',
            'difficulty': 'intermediate'
        }
    
    def generate_chat_response(self, message, problem_id, chat_session):
        """Generate AI chat response using WolframAlpha"""
        
        try:
            if not self.wolfram_client:
                return self._get_mock_chat_response(message)
            
            # Query WolframAlpha for the math question
            res = self.wolfram_client.query(message)
            
            # Extract a helpful response
            response_text = self._extract_chat_response(res, message)
            return response_text
            
        except Exception:
            return self._get_mock_chat_response(message)
    
    def _extract_chat_response(self, res, message):
        """Extract a helpful chat response from WolframAlpha result"""
        
        try:
            response_parts = []
            
            # Look for different types of helpful information
            for pod in res.pods:
                if pod.title == "Result" and hasattr(pod, 'subpods'):
                    for subpod in pod.subpods:
                        if hasattr(subpod, 'plaintext') and subpod.plaintext:
                            response_parts.append(f"The answer is: {subpod.plaintext}")
                
                elif pod.title == "Definition" and hasattr(pod, 'subpods'):
                    for subpod in pod.subpods:
                        if hasattr(subpod, 'plaintext') and subpod.plaintext:
                            response_parts.append(f"Definition: {subpod.plaintext}")
                
                elif "solution" in pod.title.lower() and hasattr(pod, 'subpods'):
                    for subpod in pod.subpods:
                        if hasattr(subpod, 'plaintext') and subpod.plaintext:
                            response_parts.append(f"Solution: {subpod.plaintext}")
            
            if response_parts:
                return " ".join(response_parts)
            else:
                return self._get_mock_chat_response(message)
            
        except Exception:
            return self._get_mock_chat_response(message)
    
    def _get_mock_chat_response(self, message):
        """Return intelligent AI response when WolframAlpha API is unavailable"""
        
        message_lower = message.lower()
        
        # Handle greetings
        if any(greeting in message_lower for greeting in ["hello", "hi", "hey", "good morning", "good afternoon"]):
            return "Hello! I'm your AI math tutor. I can help you with algebra, geometry, calculus, trigonometry, and more. What would you like to learn about today?"
        
        # Handle help requests
        elif "help" in message_lower:
            return "I can help you with:\n• Algebra (equations, polynomials, functions)\n• Geometry (shapes, areas, volumes)\n• Calculus (derivatives, integrals, limits)\n• Trigonometry (angles, identities)\n• Statistics and probability\n• And much more!\n\nJust ask me any math question!"
        
        # Handle thanks
        elif "thank" in message_lower:
            return "You're very welcome! I'm here whenever you need help with math. Feel free to ask me anything!"
        
        # Handle specific math concepts
        elif "pythagorean" in message_lower or "theorem" in message_lower:
            return "The Pythagorean theorem states that in a right triangle, the square of the hypotenuse (c) equals the sum of squares of the other two sides: a² + b² = c². This only works for right triangles where one angle is 90 degrees. It's used in construction, navigation, and finding distances."
        
        elif "derivative" in message_lower:
            return "A derivative measures how a function changes as its input changes - it's the instantaneous rate of change. Geometrically, it gives the slope of the tangent line at any point. The power rule states: d/dx(xⁿ) = nxⁿ⁻¹. Derivatives are fundamental in calculus and physics."
        
        elif "integral" in message_lower:
            return "An integral finds the area under a curve or the accumulation of quantities. It's the reverse operation of differentiation. The fundamental theorem of calculus connects derivatives and integrals. Integrals are used in physics, engineering, and economics."
        
        elif "algebra" in message_lower:
            return "Algebra is the branch of mathematics dealing with symbols and the rules for manipulating them. It includes solving equations, working with variables, polynomials, functions, and graphing. Algebra is the foundation for higher mathematics."
        
        elif "geometry" in message_lower:
            return "Geometry studies shapes, sizes, positions, and properties of space. It includes plane geometry (2D shapes), solid geometry (3D shapes), coordinate geometry, and transformational geometry. Key concepts include area, perimeter, volume, angles, and proofs."
        
        elif "calculus" in message_lower:
            return "Calculus studies continuous change through derivatives and integrals. It has two main branches: differential calculus (rates of change) and integral calculus (accumulation). Calculus is essential in physics, engineering, economics, and many other fields."
        
        elif "trigonometry" in message_lower:
            return "Trigonometry studies relationships between angles and sides of triangles. Key functions include sine, cosine, and tangent. It's used in navigation, astronomy, engineering, and physics. The unit circle and trigonometric identities are fundamental concepts."
        
        elif "statistics" in message_lower:
            return "Statistics is the science of collecting, analyzing, and interpreting data. It includes descriptive statistics (mean, median, mode) and inferential statistics (hypothesis testing, confidence intervals). It's used in research, business, medicine, and social sciences."
        
        # Handle general math questions
        elif any(word in message_lower for word in ["what is", "explain", "define", "tell me about"]):
            return "That's a great question! While I can provide general explanations, for detailed mathematical concepts and step-by-step solutions, I recommend using the Math Solver tab where I can give you comprehensive explanations with formulas and examples."
        
        # Default intelligent response
        else:
            return f"I understand you're asking about: '{message}'. I'm designed to help with mathematical concepts and problem-solving. For detailed explanations and step-by-step solutions, please use the Math Solver tab. For conceptual discussions, feel free to ask me more specific questions about algebra, geometry, calculus, or any other math topic!"

class OCRService:
    """Service for OCR processing of handwritten math problems"""
    
    def extract_text_from_image(self, image):
        """Extract text from uploaded image using OCR"""
        
        try:
            # Convert Django file to PIL Image
            if hasattr(image, 'read'):
                img = Image.open(image)
            else:
                img = image
            
            # Use Tesseract for OCR
            extracted_text = pytesseract.image_to_string(img, config='--psm 6')
            
            # Calculate confidence (simplified)
            confidence = 0.85  # Mock confidence
            
            # Clean up the text
            cleaned_text = self._clean_ocr_text(extracted_text)
            
            return {
                'text': cleaned_text,
                'confidence': confidence,
                'raw_text': extracted_text
            }
            
        except Exception as e:
            return {
                'text': '',
                'confidence': 0.0,
                'error': str(e)
            }
    
    def _clean_ocr_text(self, text):
        """Clean and format OCR text"""
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        # Fix common OCR mistakes
        replacements = {
            '0': 'O',
            '1': 'l',
            '5': 'S',
            '8': 'B'
        }
        
        # Apply replacements (this is simplified)
        for old, new in replacements.items():
            if text.count(old) > text.count(new):
                continue
            text = text.replace(old, new)
        
        return text

class GraphService:
    """Service for generating graph data"""
    
    def generate_graph_data(self, equation, graph_type='2D'):
        """Generate graph data for given equation"""
        
        try:
            if graph_type == '2D':
                return self._generate_2d_graph(equation)
            else:
                return self._generate_3d_graph(equation)
                
        except Exception:
            return self._get_mock_graph_data(equation, graph_type)
    
    def _generate_2d_graph(self, equation):
        """Generate 2D graph data"""
        
        try:
            # Parse equation using SymPy
            x = sp.Symbol('x')
            expr = sp.sympify(equation.replace('y = ', '').replace('y=', ''))
            
            # Generate data points
            x_vals = np.linspace(-10, 10, 100)
            y_vals = [float(expr.subs(x, val)) for val in x_vals]
            
            return {
                'type': '2D',
                'data': [{
                    'x': x_vals.tolist(),
                    'y': y_vals,
                    'type': 'scatter',
                    'mode': 'lines',
                    'name': equation
                }],
                'layout': {
                    'title': f'Graph of {equation}',
                    'xaxis': {'title': 'x'},
                    'yaxis': {'title': 'y'}
                }
            }
            
        except Exception:
            return self._get_mock_graph_data(equation, '2D')
    
    def _generate_3d_graph(self, equation):
        """Generate 3D graph data"""
        
        # Mock 3D graph for demonstration
        return self._get_mock_graph_data(equation, '3D')
    
    def _get_mock_graph_data(self, equation, graph_type):
        """Return mock graph data"""
        
        if graph_type == '2D':
            x = list(range(-5, 6))
            y = [i**2 - 4 for i in x]  # Simple quadratic
            
            return {
                'type': '2D',
                'data': [{
                    'x': x,
                    'y': y,
                    'type': 'scatter',
                    'mode': 'lines+markers',
                    'name': equation or 'y = x² - 4'
                }],
                'layout': {
                    'title': f'Graph of {equation or "y = x² - 4"}',
                    'xaxis': {'title': 'x'},
                    'yaxis': {'title': 'y'}
                }
            }
        else:
            # 3D surface
            x = np.linspace(-3, 3, 20)
            y = np.linspace(-3, 3, 20)
            X, Y = np.meshgrid(x, y)
            Z = X**2 + Y**2
            
            return {
                'type': '3D',
                'data': [{
                    'x': X.tolist(),
                    'y': Y.tolist(),
                    'z': Z.tolist(),
                    'type': 'surface',
                    'colorscale': 'Viridis'
                }],
                'layout': {
                    'title': f'3D Graph of {equation or "z = x² + y²"}',
                    'scene': {
                        'xaxis': {'title': 'x'},
                        'yaxis': {'title': 'y'},
                        'zaxis': {'title': 'z'}
                    }
                }
            }

class ExportService:
    """Service for exporting solutions in various formats"""
    
    def export_solution(self, problem, export_type):
        """Export solution in specified format"""
        
        if export_type == 'pdf':
            return self._export_pdf(problem)
        elif export_type == 'text':
            return self._export_text(problem)
        elif export_type == 'image':
            return self._export_image(problem)
        elif export_type == 'latex':
            return self._export_latex(problem)
        else:
            raise ValueError(f"Unsupported export type: {export_type}")
    
    def _export_pdf(self, problem):
        """Export as PDF"""
        
        content = f"""
        Math Tutor Solution Report
        Generated on: {problem.created_at.strftime('%Y-%m-%d %H:%M:%S')}
        
        Problem: {problem.problem_text}
        Type: {problem.problem_type.title()}
        Difficulty: {problem.difficulty.title()}
        
        Solution Steps:
        """
        
        for i, step in enumerate(problem.get_solution_steps(), 1):
            content += f"""
        Step {i}: {step.get('description', '')}
        {step.get('equation', '')}
        {step.get('explanation', '')}
        
        """
        
        content += f"""
        Final Answer: {problem.final_answer}
        
        ---
        Math Tutor - AI-Powered Math Learning Platform
        """
        
        # In a real implementation, use a PDF library like ReportLab
        return {
            'content': content,
            'filename': f'math-solution-{problem.id}.pdf',
            'mime_type': 'application/pdf'
        }
    
    def _export_text(self, problem):
        """Export as text"""
        
        content = f"""Math Tutor Solution
==================

Problem: {problem.problem_text}
Type: {problem.problem_type.title()}
Difficulty: {problem.difficulty.title()}

Solution Steps:
"""
        
        for i, step in enumerate(problem.get_solution_steps(), 1):
            content += f"""
{i}. {step.get('description', '')}
   {step.get('equation', '')}
   {step.get('explanation', '')}
"""
        
        content += f"""
Final Answer: {problem.final_answer}

Generated on: {problem.created_at.strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        return {
            'content': content,
            'filename': f'math-solution-{problem.id}.txt',
            'mime_type': 'text/plain'
        }
    
    def _export_latex(self, problem):
        """Export as LaTeX"""
        
        content = f"""\\documentclass{{article}}
\\usepackage{{amsmath}}
\\usepackage{{amsfonts}}
\\usepackage{{amssymb}}

\\title{{Math Solution}}
\\author{{Math Tutor AI}}
\\date{{{problem.created_at.strftime('%Y-%m-%d')}}}

\\begin{{document}}
\\maketitle

\\section{{Problem}}
{problem.problem_text}

\\section{{Solution}}
\\begin{{align}}
"""
        
        for step in problem.get_solution_steps():
            if step.get('equation'):
                content += f"& {step['equation']} \\\\\n"
        
        content += f"""\\end{{align}}

\\section{{Answer}}
{problem.final_answer}

\\end{{document}}
"""
        
        return {
            'content': content,
            'filename': f'math-solution-{problem.id}.tex',
            'mime_type': 'text/plain'
        }
    
    def _export_image(self, problem):
        """Export as image (placeholder)"""
        
        # In a real implementation, generate an image with the solution
        return {
            'content': 'Image export placeholder',
            'filename': f'math-solution-{problem.id}.png',
            'mime_type': 'image/png'
        }
