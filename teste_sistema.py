"""
Script de teste rápido para verificar dependências e funcionalidades básicas
"""

import sys

print("="*70)
print(" TESTE DE DEPENDÊNCIAS E FUNCIONALIDADES ")
print("="*70)

# Testar imports
print("\n1. Testando imports...")
try:
    import numpy as np
    print("   ✓ numpy")
except ImportError:
    print("   ✗ numpy não encontrado - execute: pip install numpy")
    sys.exit(1)

try:
    import scipy
    from scipy import signal
    print("   ✓ scipy")
except ImportError:
    print("   ✗ scipy não encontrado - execute: pip install scipy")
    sys.exit(1)

try:
    import matplotlib
    import matplotlib.pyplot as plt
    print("   ✓ matplotlib")
except ImportError:
    print("   ✗ matplotlib não encontrado - execute: pip install matplotlib")
    sys.exit(1)

try:
    import control as ctrl
    print("   ✓ control")
except ImportError:
    print("   ✗ control não encontrado - execute: pip install control")
    sys.exit(1)

# Testar módulos locais
print("\n2. Testando módulos locais...")
try:
    from utils import butter_order
    print("   ✓ utils.py")
except ImportError as e:
    print(f"   ✗ utils.py - {e}")
    sys.exit(1)

try:
    from circuitos import sallen_key_lowpass
    print("   ✓ circuitos.py")
except ImportError as e:
    print(f"   ✗ circuitos.py - {e}")
    sys.exit(1)

# Teste rápido de cálculo
print("\n3. Testando cálculo de ordem do filtro...")
try:
    fp = 6004
    fs = 6504
    Ap = 1
    As = 8
    
    n, wc = butter_order(fp, fs, Ap, As)
    fc = wc / (2 * np.pi)
    
    print(f"   Especificações:")
    print(f"     fp = {fp} Hz, fs = {fs} Hz")
    print(f"     Ap = {Ap} dB, As = {As} dB")
    print(f"   Resultados:")
    print(f"     Ordem mínima: n = {n}")
    print(f"     Frequência de corte: fc = {fc:.2f} Hz")
    print("   ✓ Cálculo realizado com sucesso")
except Exception as e:
    print(f"   ✗ Erro no cálculo: {e}")
    sys.exit(1)

# Teste de geração de filtro
print("\n4. Testando geração de filtro...")
try:
    num, den = signal.butter(n, wc, btype='low', analog=True, output='ba')
    sys_test = ctrl.TransferFunction(num, den)
    poles = ctrl.poles(sys_test)
    
    print(f"   Filtro Butterworth de ordem {n} criado")
    print(f"   Número de polos: {len(poles)}")
    
    # Verificar estabilidade
    estavel = all(p.real < 0 for p in poles)
    if estavel:
        print("   ✓ Sistema estável (todos os polos em Re(s) < 0)")
    else:
        print("   ✗ Sistema instável")
        
except Exception as e:
    print(f"   ✗ Erro ao gerar filtro: {e}")
    sys.exit(1)

print("\nO sistema está pronto para executar:")
print("  - python filtro_passa_baixas.py")
print("  - python filtro_passa_banda.py")
print("="*70 + "\n")
