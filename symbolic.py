"""
Módulo: symbolic.py
Descrição: Classes para manipulação simbólica de expressões matemáticas
Representa expressões como objetos simbólicos para facilitar a exibição
"""


class Expression:
    """Classe base para expressões simbólicas"""
    
    def __str__(self):
        return "Expression"
    
    def __repr__(self):
        return str(self)


class Fraction(Expression):
    """Representa uma fração"""
    
    def __init__(self, numerator, denominator):
        self.num = numerator
        self.den = denominator
    
    def __str__(self):
        return f"({self.num})/({self.den})"


class Sum(Expression):
    """Representa uma soma de expressões"""
    
    def __init__(self, *terms):
        self.terms = terms
    
    def __str__(self):
        if not self.terms:
            return "0"
        result = str(self.terms[0])
        for term in self.terms[1:]:
            term_str = str(term)
            if term_str[0] == '-':
                result += f" - {term_str[1:]}"
            else:
                result += f" + {term_str}"
        return result


class Product(Expression):
    """Representa um produto de expressões"""
    
    def __init__(self, *factors):
        self.factors = factors
    
    def __str__(self):
        return " * ".join(f"({f})" for f in self.factors)


class Power(Expression):
    """Representa uma potência"""
    
    def __init__(self, base, exponent):
        self.base = base
        self.exp = exponent
    
    def __str__(self):
        if self.exp == 1:
            return str(self.base)
        return f"({self.base})^{self.exp}"


class Log(Expression):
    """Representa logaritmo natural"""
    
    def __init__(self, argument):
        self.arg = argument
    
    def __str__(self):
        return f"ln|{self.arg}|"


class ArcTan(Expression):
    """Representa arcotangente"""
    
    def __init__(self, argument):
        self.arg = argument
    
    def __str__(self):
        return f"arctan({self.arg})"


class Variable(Expression):
    """Representa uma variável"""
    
    def __init__(self, name):
        self.name = name
    
    def __str__(self):
        return self.name


class Constant(Expression):
    """Representa uma constante numérica"""
    
    def __init__(self, value):
        self.value = value
    
    def __str__(self):
        if isinstance(self.value, float):
            return f"{self.value:g}"
        return str(self.value)
