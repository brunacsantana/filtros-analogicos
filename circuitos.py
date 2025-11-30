"""
Cálculo de componentes para circuitos eletrônicos com amplificadores operacionais

Implementa topologias de filtros ativos:
- Sallen-Key (VCVS)
- Múltipla Realimentação (MFB)
"""
import numpy as np


def sallen_key_lowpass(wc, Q, K=1.0, C=None):
    """
    Calcula componentes para filtro passa-baixas Sallen-Key de 2ª ordem
    
    Topologia Sallen-Key (ganho unitário, K=1):
    
    Função de transferência: H(s) = K*wc² / (s² + wc/Q*s + wc²)
    
    Args:
        wc: Frequência de corte (rad/s)
        Q: Fator de qualidade
        K: Ganho DC (tipicamente 1 para Butterworth)
        C: Valor base dos capacitores (F). Se None, usa 100nF
    
    Returns:
        dict com valores de R1, R2, C1, C2, Ra, Rb
    """
    if C is None:
        C = 100e-9  # 100 nF padrão
    
    # Para Sallen-Key com ganho unitário (K=1):
    # Escolhemos C1 = C2 = C
    C1 = C2 = C
    
    # R1 e R2 calculados a partir de wc e Q
    # Para Q e wc dados:
    # R1 = 2Q / (wc * C)
    # R2 = 1 / (2Q * wc * C)
    
    R1 = 2 * Q / (wc * C)
    R2 = 1 / (2 * Q * wc * C)
    
    # Para ganho K (se diferente de 1):
    # Ra e Rb formam divisor resistivo no feedback
    if K > 1:
        Ra = 10e3  # 10kΩ base
        Rb = Ra * (K - 1)
    else:
        Ra = 0
        Rb = 0
    
    return {
        "topologia": "Sallen-Key Passa-Baixas",
        "R1": R1,
        "R2": R2,
        "C1": C1,
        "C2": C2,
        "Ra": Ra,
        "Rb": Rb,
        "K": K,
        "wc": wc,
        "Q": Q
    }


def sallen_key_highpass(wc, Q, K=1.0, R=None):
    """
    Calcula componentes para filtro passa-altas Sallen-Key de 2ª ordem
    
    Args:
        wc: Frequência de corte (rad/s)
        Q: Fator de qualidade
        K: Ganho DC
        R: Valor base dos resistores (Ohms). Se None, usa 10kΩ
    
    Returns:
        dict com valores de R1, R2, C1, C2, Ra, Rb
    """
    if R is None:
        R = 10e3  # 10 kΩ padrão
    
    R1 = R2 = R
    
    C1 = 2 * Q / (wc * R)
    C2 = 1 / (2 * Q * wc * R)
    
    if K > 1:
        Ra = 10e3
        Rb = Ra * (K - 1)
    else:
        Ra = 0
        Rb = 0
    
    return {
        "topologia": "Sallen-Key Passa-Altas",
        "R1": R1,
        "R2": R2,
        "C1": C1,
        "C2": C2,
        "Ra": Ra,
        "Rb": Rb,
        "K": K,
        "wc": wc,
        "Q": Q
    }


def mfb_lowpass(wc, Q, K, C=None):
    """
    Calcula componentes para filtro passa-baixas MFB (Multiple Feedback)
    
    Args:
        wc: Frequência de corte (rad/s)
        Q: Fator de qualidade
        K: Ganho (tipicamente negativo)
        C: Valor base dos capacitores (F)
    
    Returns:
        dict com valores dos componentes
    """
    if C is None:
        C = 100e-9
    
    C1 = C2 = C
    
    # Para MFB passa-baixas:
    R1 = Q / (K * wc * C)
    R2 = Q / ((2*Q**2 - K) * wc * C)
    R3 = 2*Q / (wc * C)
    
    return {
        "topologia": "MFB Passa-Baixas",
        "R1": R1,
        "R2": R2,
        "R3": R3,
        "C1": C1,
        "C2": C2,
        "K": K,
        "wc": wc,
        "Q": Q
    }


def print_componentes(circuito):
    """Imprime os valores dos componentes de forma legível"""
    print("\n" + "="*60)
    print(f"CIRCUITO: {circuito['topologia']}")
    print("="*60)
    
    print(f"\nParâmetros do Filtro:")
    print(f"  Frequência de corte (fc): {circuito['wc']/(2*np.pi):.2f} Hz")
    print(f"  Fator de qualidade (Q): {circuito['Q']:.4f}")
    print(f"  Ganho (K): {circuito['K']:.4f}")
    
    print(f"\nResistores:")
    if 'R1' in circuito:
        print(f"  R1 = {formatar_valor(circuito['R1'], 'Ω')}")
    if 'R2' in circuito:
        print(f"  R2 = {formatar_valor(circuito['R2'], 'Ω')}")
    if 'R3' in circuito and circuito.get('R3', 0) > 0:
        print(f"  R3 = {formatar_valor(circuito['R3'], 'Ω')}")
    if 'Ra' in circuito and circuito.get('Ra', 0) > 0:
        print(f"  Ra = {formatar_valor(circuito['Ra'], 'Ω')}")
    if 'Rb' in circuito and circuito.get('Rb', 0) > 0:
        print(f"  Rb = {formatar_valor(circuito['Rb'], 'Ω')}")
    
    print(f"\nCapacitores:")
    if 'C1' in circuito:
        print(f"  C1 = {formatar_valor(circuito['C1'], 'F')}")
    if 'C2' in circuito:
        print(f"  C2 = {formatar_valor(circuito['C2'], 'F')}")
    
    print("="*60 + "\n")


def formatar_valor(valor, unidade):
    """Formata valores com prefixos SI apropriados"""
    if valor == 0:
        return f"0 {unidade}"
    
    prefixos = [
        (1e-12, 'p'),
        (1e-9, 'n'),
        (1e-6, 'μ'),
        (1e-3, 'm'),
        (1, ''),
        (1e3, 'k'),
        (1e6, 'M')
    ]
    
    for escala, prefixo in reversed(prefixos):
        if abs(valor) >= escala:
            return f"{valor/escala:.2f} {prefixo}{unidade}"
    
    return f"{valor:.2e} {unidade}"


def calcular_ganho_butterworth(n):
    """
    Calcula o ganho necessário para cada seção de 2ª ordem
    em filtros Butterworth em cascata
    
    Args:
        n: Ordem total do filtro
    
    Returns:
        lista de ganhos para cada seção
    """
    # Para Butterworth, tipicamente usamos ganho unitário (K=1) em topologia Sallen-Key
    num_secoes = n // 2
    return [1.0] * num_secoes


def calcular_Q_butterworth(n, k):
    """
    Calcula o fator Q para a k-ésima seção de 2ª ordem
    de um filtro Butterworth de ordem n
    
    Args:
        n: Ordem total do filtro
        k: Índice da seção (1, 2, 3, ...)
    
    Returns:
        Q da seção k
    """
    theta_k = (2*k - 1) * np.pi / (2*n)
    Q = 1 / (2 * np.cos(theta_k))
    return Q
