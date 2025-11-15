"""
Módulo: polynomial.py
Descrição: Classe para representação e manipulação de polinômios
Funções racionais são representadas como listas de coeficientes
"""

import math


class Polynomial:
    """
    Representa um polinômio como uma lista de coeficientes.
    Exemplo: [2, 3, 1] representa 2 + 3x + x²
    """
    
    def __init__(self, coefficients):
        """
        Inicializa um polinômio
        
        Args:
            coefficients: lista de coeficientes [a₀, a₁, a₂, ...] para a₀ + a₁x + a₂x² + ...
        """
        self.coeffs = list(coefficients) if coefficients else [0]
        self._remove_leading_zeros()
    
    def _remove_leading_zeros(self):
        """Remove zeros à direita (coeficientes de maior grau)"""
        while len(self.coeffs) > 1 and self.coeffs[-1] == 0:
            self.coeffs.pop()
    
    def degree(self):
        """Retorna o grau do polinômio"""
        return len(self.coeffs) - 1
    
    def evaluate(self, x):
        """
        Avalia o polinômio em um ponto x
        Usa o método de Horner para eficiência
        """
        if not self.coeffs:
            return 0
        
        result = self.coeffs[-1]
        for i in range(len(self.coeffs) - 2, -1, -1):
            result = result * x + self.coeffs[i]
        return result
    
    def __add__(self, other):
        """Soma de polinômios"""
        if isinstance(other, (int, float)):
            result = self.coeffs.copy()
            result[0] += other
            return Polynomial(result)
        
        max_len = max(len(self.coeffs), len(other.coeffs))
        result = [0] * max_len
        
        for i in range(len(self.coeffs)):
            result[i] += self.coeffs[i]
        for i in range(len(other.coeffs)):
            result[i] += other.coeffs[i]
        
        return Polynomial(result)
    
    def __sub__(self, other):
        """Subtração de polinômios"""
        if isinstance(other, (int, float)):
            result = self.coeffs.copy()
            result[0] -= other
            return Polynomial(result)
        
        max_len = max(len(self.coeffs), len(other.coeffs))
        result = [0] * max_len
        
        for i in range(len(self.coeffs)):
            result[i] += self.coeffs[i]
        for i in range(len(other.coeffs)):
            result[i] -= other.coeffs[i]
        
        return Polynomial(result)
    
    def __mul__(self, other):
        """Multiplicação de polinômios"""
        if isinstance(other, (int, float)):
            return Polynomial([c * other for c in self.coeffs])
        
        result = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        
        for i in range(len(self.coeffs)):
            for j in range(len(other.coeffs)):
                result[i + j] += self.coeffs[i] * other.coeffs[j]
        
        return Polynomial(result)
    
    def __truediv__(self, scalar):
        """Divisão por escalar"""
        if isinstance(scalar, (int, float)) and scalar != 0:
            return Polynomial([c / scalar for c in self.coeffs])
        raise ValueError("Divisão por zero ou tipo inválido")
    
    def __pow__(self, n):
        """Eleva o polinômio à potência n"""
        if not isinstance(n, int) or n < 0:
            raise ValueError("Potência deve ser um inteiro não-negativo")
        
        if n == 0:
            return Polynomial([1])
        
        result = Polynomial(self.coeffs)
        for _ in range(n - 1):
            result = result * self
        return result
    
    def __str__(self):
        """Representação em string do polinômio"""
        if not self.coeffs or all(c == 0 for c in self.coeffs):
            return "0"
        
        terms = []
        for i, coef in enumerate(self.coeffs):
            if coef == 0:
                continue
            
            # Formatar coeficiente
            if i == 0:
                terms.append(f"{coef:g}")
            elif i == 1:
                if coef == 1:
                    terms.append("x")
                elif coef == -1:
                    terms.append("-x")
                else:
                    terms.append(f"{coef:g}x")
            else:
                if coef == 1:
                    terms.append(f"x^{i}")
                elif coef == -1:
                    terms.append(f"-x^{i}")
                else:
                    terms.append(f"{coef:g}x^{i}")
        
        if not terms:
            return "0"
        
        # Juntar termos com sinais apropriados
        result = terms[0]
        for term in terms[1:]:
            if term[0] == '-':
                result += f" - {term[1:]}"
            else:
                result += f" + {term}"
        
        return result
    
    def __repr__(self):
        return f"Polynomial({self.coeffs})"
    
    @staticmethod
    def from_roots(roots):
        """
        Cria um polinômio a partir de suas raízes
        Exemplo: roots = [1, 2] -> (x - 1)(x - 2) = x² - 3x + 2
        """
        result = Polynomial([1])
        for root in roots:
            result = result * Polynomial([-root, 1])
        return result
    
    def derivative(self):
        """Retorna a derivada do polinômio"""
        if len(self.coeffs) <= 1:
            return Polynomial([0])
        
        deriv = [i * self.coeffs[i] for i in range(1, len(self.coeffs))]
        return Polynomial(deriv)
    
    def integrate(self):
        """
        Retorna a integral indefinida do polinômio (sem constante)
        ∫(a₀ + a₁x + a₂x² + ...) dx = a₀x + a₁x²/2 + a₂x³/3 + ...
        """
        integral = [0] + [self.coeffs[i] / (i + 1) for i in range(len(self.coeffs))]
        return Polynomial(integral)


def solve_linear_system(matrix, vector):
    """
    Resolve um sistema linear Ax = b usando eliminação gaussiana
    
    Args:
        matrix: matriz A (lista de listas)
        vector: vetor b (lista)
    
    Returns:
        solução x (lista)
    """
    n = len(vector)
    # Criar matriz aumentada
    aug = [matrix[i] + [vector[i]] for i in range(n)]
    
    # Eliminação gaussiana com pivotamento parcial
    for i in range(n):
        # Encontrar pivô
        max_row = i
        for k in range(i + 1, n):
            if abs(aug[k][i]) > abs(aug[max_row][i]):
                max_row = k
        aug[i], aug[max_row] = aug[max_row], aug[i]
        
        # Tornar todos os elementos abaixo do pivô zero
        for k in range(i + 1, n):
            if aug[i][i] == 0:
                continue
            factor = aug[k][i] / aug[i][i]
            for j in range(i, n + 1):
                aug[k][j] -= factor * aug[i][j]
    
    # Substituição reversa
    solution = [0] * n
    for i in range(n - 1, -1, -1):
        if aug[i][i] == 0:
            solution[i] = 0
        else:
            solution[i] = aug[i][n]
            for j in range(i + 1, n):
                solution[i] -= aug[i][j] * solution[j]
            solution[i] /= aug[i][i]
    
    return solution
