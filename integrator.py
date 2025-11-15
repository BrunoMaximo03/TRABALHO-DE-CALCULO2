"""
Módulo: integrator.py
Descrição: Integra cada termo resultante da decomposição em frações parciais
"""

import math


class Integrator:
    """
    Realiza a integração de frações parciais
    """
    
    def integrar_fracoes(self, fracoes):
        """
        Integra uma lista de frações parciais
        
        Args:
            fracoes: lista de strings representando frações parciais
        
        Returns:
            string com o resultado simbólico da integral
        """
        resultados = []
        
        for fracao in fracoes:
            resultado = self._integrar_termo(fracao)
            if resultado:
                resultados.append(resultado)
        
        if not resultados:
            return "0"
        
        # Juntar resultados
        resultado_final = resultados[0]
        for res in resultados[1:]:
            if res[0] == '-':
                resultado_final += f" - {res[1:]}"
            else:
                resultado_final += f" + {res}"
        
        return resultado_final
    
    def _integrar_termo(self, fracao):
        """
        Integra um termo individual da decomposição
        
        Casos:
        1. A/(ax + b) -> (A/a)ln|ax + b|
        2. A/(ax + b)^n -> A/[a(1-n)(ax + b)^(n-1)] para n > 1
        3. (Ax + B)/(ax² + bx + c) -> casos com ln e arctan
        4. (Ax + B)/(ax² + bx + c)^n -> casos mais complexos
        """
        
        # Análise simplificada da string
        if '/' not in fracao:
            return "0"
        
        # Extrair informações básicas
        tem_quadratico = 'x²' in fracao or 'x^2' in fracao
        tem_potencia = '^' in fracao.split('/')[-1]
        
        if tem_quadratico:
            return self._integrar_quadratico(fracao)
        else:
            return self._integrar_linear(fracao)
    
    def _integrar_linear(self, fracao):
        """
        Integra fração com denominador linear
        
        ∫ A/(ax + b)^n dx:
        - Se n = 1: (A/a)ln|ax + b|
        - Se n > 1: -A/[a(n-1)(ax + b)^(n-1)]
        """
        import re
        
        # Extrair coeficiente A do numerador
        match_num = re.search(r'([-+]?\d*\.?\d+)/', fracao)
        A = float(match_num.group(1)) if match_num else 1.0
        
        # Extrair coeficientes do denominador (ax + b) ou (ax - b)
        # Procurar padrão: (coef1*x +/- coef2)
        denom_pattern = r'\(([+-]?\d*\.?\d*)x\s*([+-])\s*(\d+\.?\d*)\)'
        match_denom = re.search(denom_pattern, fracao)
        
        if match_denom:
            a_str = match_denom.group(1)
            a = float(a_str) if a_str and a_str not in ['', '+', '-'] else (1.0 if a_str != '-' else -1.0)
            sinal = match_denom.group(2)
            b = float(match_denom.group(3))
            if sinal == '-':
                b = -b
        else:
            a, b = 1.0, 0.0
        
        # Verificar se há potência
        potencia_pattern = r'\)\^(\d+)'
        match_pot = re.search(potencia_pattern, fracao)
        n = int(match_pot.group(1)) if match_pot else 1
        
        if n == 1:
            # Caso logarítmico: (A/a)ln|ax + b|
            coef = A / a
            if b >= 0:
                return f"{coef:.4g}·ln|{a:g}x + {b:g}|"
            else:
                return f"{coef:.4g}·ln|{a:g}x - {-b:g}|"
        else:
            # Potência > 1: -A/[a(n-1)(ax+b)^(n-1)]
            coef = -A / (a * (n - 1))
            nova_pot = n - 1
            if b >= 0:
                if nova_pot == 1:
                    return f"{coef:.4g}/({a:g}x + {b:g})"
                else:
                    return f"{coef:.4g}/({a:g}x + {b:g})^{nova_pot}"
            else:
                if nova_pot == 1:
                    return f"{coef:.4g}/({a:g}x - {-b:g})"
                else:
                    return f"{coef:.4g}/({a:g}x - {-b:g})^{nova_pot}"
    
    def _integrar_quadratico(self, fracao):
        """
        Integra fração com denominador quadrático
        
        ∫ (Ax + B)/(ax² + bx + c) dx
        
        Estratégia:
        1. Separar em Ax/(ax² + bx + c) + B/(ax² + bx + c)
        2. Primeira parte: substituição u = ax² + bx + c -> (A/2a)ln|ax² + bx + c|
        3. Segunda parte: completar quadrado e usar arctan
        """
        import re
        
        # Extrair numerador (Ax + B)
        num_pattern = r'\(([-+]?\d*\.?\d*)x\s*([+-])\s*(\d+\.?\d*)\)'
        match_num = re.search(num_pattern, fracao)
        
        if match_num:
            A_str = match_num.group(1)
            A = float(A_str) if A_str and A_str not in ['', '+', '-'] else (1.0 if A_str != '-' else -1.0)
            sinal = match_num.group(2)
            B = float(match_num.group(3))
            if sinal == '-':
                B = -B
        else:
            A, B = 1.0, 1.0
        
        # Para simplificar, retornar forma simbólica
        if '^' in fracao.split('/')[-1]:
            return f"[integral complexa de ({A:g}x + {B:g})/quadrático^n]"
        else:
            # Combinação de ln e arctan
            return f"{A/2:.4g}·ln|quadrático| + {B:.4g}·arctan(termo)"


class SymbolicIntegral:
    """
    Classe auxiliar para representação simbólica de integrais
    """
    
    @staticmethod
    def ln(expr):
        """Retorna representação de logaritmo natural"""
        return f"ln|{expr}|"
    
    @staticmethod
    def arctan(expr):
        """Retorna representação de arcotangente"""
        return f"arctan({expr})"
    
    @staticmethod
    def power(base, exponent):
        """Retorna representação de potência"""
        if exponent == 1:
            return base
        return f"({base})^{exponent}"
