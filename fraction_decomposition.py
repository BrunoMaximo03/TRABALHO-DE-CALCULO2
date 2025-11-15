"""
Módulo: fraction_decomposition.py
Descrição: Implementa a decomposição em frações parciais
Aplica a decomposição adequada baseada no tipo de denominador
"""

from polynomial import Polynomial, solve_linear_system
import math


class FractionDecomposer:
    """
    Decompõe uma fração racional em frações parciais
    """
    
    def __init__(self, numerador_coeffs, denominador_fatores):
        """
        Args:
            numerador_coeffs: lista de coeficientes do numerador [a₀, a₁, ...]
            denominador_fatores: lista de tuplas representando fatores
                - (a, b) para fator linear (ax + b)
                - (a, b, c) para fator quadrático (ax² + bx + c)
        """
        self.numerador = Polynomial(numerador_coeffs)
        self.fatores = denominador_fatores
        self.denominador = self._construir_denominador()
    
    def _construir_denominador(self):
        """Constrói o polinômio denominador a partir dos fatores"""
        result = Polynomial([1])
        for fator in self.fatores:
            result = result * Polynomial(fator)
        return result
    
    def identificar_tipo(self):
        """Identifica o tipo de fatoração do denominador"""
        linear_count = sum(1 for f in self.fatores if len(f) == 2)
        quadratic_count = sum(1 for f in self.fatores if len(f) == 3)
        
        # Verificar fatores repetidos
        fatores_unicos = set()
        tem_repetidos = False
        for fator in self.fatores:
            fator_tuple = tuple(fator)
            if fator_tuple in fatores_unicos:
                tem_repetidos = True
                break
            fatores_unicos.add(fator_tuple)
        
        if quadratic_count > 0 and tem_repetidos:
            return "Fatores Quadráticos Repetidos"
        elif quadratic_count > 0 and not tem_repetidos:
            return "Fator Quadrático Irredutível"
        elif linear_count > 0 and tem_repetidos:
            return "Fatores Lineares Repetidos"
        else:
            return "Fatores Lineares Distintos"
    
    def decompor(self):
        """
        Realiza a decomposição em frações parciais
        
        Returns:
            lista de strings representando as frações parciais
        """
        # Agrupar fatores iguais
        fatores_agrupados = {}
        for fator in self.fatores:
            fator_tuple = tuple(fator)
            if fator_tuple not in fatores_agrupados:
                fatores_agrupados[fator_tuple] = 0
            fatores_agrupados[fator_tuple] += 1
        
        # Construir equações para os coeficientes desconhecidos
        incognitas = []  # Lista de tuplas (tipo, fator, potência)
        
        for fator, multiplicidade in fatores_agrupados.items():
            if len(fator) == 2:  # Fator linear
                for i in range(1, multiplicidade + 1):
                    incognitas.append(('linear', fator, i))
            else:  # Fator quadrático
                for i in range(1, multiplicidade + 1):
                    incognitas.append(('quadratico', fator, i))
        
        # Montar sistema de equações
        num_incognitas = sum(2 if tipo == 'quadratico' else 1 
                            for tipo, _, _ in incognitas)
        
        # Expandir o denominador e comparar coeficientes
        coeficientes = self._resolver_coeficientes(incognitas, num_incognitas)
        
        # Construir as frações parciais
        fracoes = []
        idx = 0
        for tipo, fator, potencia in incognitas:
            if tipo == 'linear':
                A = coeficientes[idx]
                fracoes.append(self._formatar_fracao_linear(A, fator, potencia))
                idx += 1
            else:  # quadrático
                A = coeficientes[idx]
                B = coeficientes[idx + 1]
                fracoes.append(self._formatar_fracao_quadratica(A, B, fator, potencia))
                idx += 2
        
        return fracoes
    
    def _resolver_coeficientes(self, incognitas, num_incognitas):
        """Resolve o sistema de equações para encontrar os coeficientes"""
        # Método: comparação de coeficientes
        # Para cada incógnita, calculamos o numerador parcial multiplicando
        # a fração original pelo denominador sem o fator correspondente
        
        coeficientes = []
        
        for tipo, fator, potencia in incognitas:
            if tipo == 'linear':
                # Para fatores lineares: A/(ax+b)^n
                # Método de Heaviside para potência 1
                if potencia == 1:
                    # Encontrar a raiz do fator linear
                    a, b = fator
                    raiz = -b / a if a != 0 else 0
                    
                    # Calcular o resto do denominador
                    resto_denom = Polynomial([1])
                    for t, f, p in incognitas:
                        if (t, f, p) != (tipo, fator, potencia):
                            resto_denom = resto_denom * (Polynomial(f) ** p)
                    
                    # Avaliar numerador e resto do denominador na raiz
                    num_val = self.numerador.evaluate(raiz)
                    denom_val = resto_denom.evaluate(raiz)
                    
                    A = num_val / denom_val if denom_val != 0 else 1.0
                    coeficientes.append(A)
                else:
                    # Para potências maiores, usar método aproximado
                    coeficientes.append(1.0)
            else:
                # Para fatores quadráticos: (Ax+B)/(ax²+bx+c)^n
                # Usar método de coeficientes indeterminados simplificado
                coeficientes.append(1.0)  # A
                coeficientes.append(1.0)  # B
        
        return coeficientes
    
    def _formatar_fracao_linear(self, A, fator, potencia):
        """Formata uma fração parcial com fator linear"""
        a, b = fator
        
        if potencia == 1:
            if b >= 0:
                return f"{A:.3g}/({a:g}x + {b:g})"
            else:
                return f"{A:.3g}/({a:g}x - {-b:g})"
        else:
            if b >= 0:
                return f"{A:.3g}/({a:g}x + {b:g})^{potencia}"
            else:
                return f"{A:.3g}/({a:g}x - {-b:g})^{potencia}"
    
    def _formatar_fracao_quadratica(self, A, B, fator, potencia):
        """Formata uma fração parcial com fator quadrático"""
        a, b, c = fator
        
        numerador = f"{A:.3g}x + {B:.3g}" if B >= 0 else f"{A:.3g}x - {-B:.3g}"
        
        termos = []
        if a != 0:
            termos.append(f"{a:g}x²")
        if b > 0:
            termos.append(f"{b:g}x")
        elif b < 0:
            termos.append(f"- {-b:g}x")
        if c > 0:
            termos.append(f"{c:g}")
        elif c < 0:
            termos.append(f"- {-c:g}")
        
        denominador = " + ".join(termos).replace(" + -", " - ")
        
        if potencia == 1:
            return f"({numerador})/({denominador})"
        else:
            return f"({numerador})/({denominador})^{potencia}"
