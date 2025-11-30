"""
Funções auxiliares para projeto de filtros analógicos
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
import control as ctrl
import warnings


def butter_order(fp, fs, Ap, As):
    """
    Calcula a ordem do filtro Butterworth
    
    Args:
        fp: Frequência de passagem (Hz)
        fs: Frequência de corte (Hz)
        Ap: Atenuação máxima na banda passante (dB)
        As: Atenuação na banda de corte (dB)
    
    Returns:
        n: Ordem do filtro
        wc: Frequência de corte natural (rad/s)
    """
    wp = 2 * np.pi * fp
    ws = 2 * np.pi * fs
    
    # Cálculo da ordem
    num = np.log10((10**(0.1*As) - 1) / (10**(0.1*Ap) - 1))
    den = 2 * np.log10(ws / wp)
    n = np.ceil(num / den)
    
    # Frequência de corte (-3dB)
    wc = wp / ((10**(0.1*Ap) - 1)**(1/(2*n)))
    
    return int(n), wc


def print_transfer_function(num, den, name="H(s)"):
    """Imprime a função de transferência de forma legível"""
    print(f"\n{'='*50}")
    print(f"Função de Transferência: {name}")
    print(f"{'='*50}")
    
    print("\nNumerador:")
    for i, coef in enumerate(reversed(num)):
        if abs(coef) > 1e-10:
            if i == 0:
                print(f"  {coef:.6e}")
            else:
                print(f"  {coef:.6e} * s^{i}")
    
    print("\nDenominador:")
    for i, coef in enumerate(reversed(den)):
        if abs(coef) > 1e-10:
            if i == 0:
                print(f"  {coef:.6e}")
            else:
                print(f"  {coef:.6e} * s^{i}")
    
    print(f"{'='*50}\n")


def plot_bode(sys, fp, fs, Ap, As, title="Diagrama de Bode"):
    """
    Plota o diagrama de Bode com marcações das especificações
    
    Args:
        sys: Sistema (scipy.signal ou control)
        fp: Frequência de passagem (Hz)
        fs: Frequência de corte (Hz)
        Ap: Atenuação na banda passante (dB)
        As: Atenuação na banda de corte (dB)
        title: Título do gráfico
    """
    # Converter para sistema control se necessário
    if isinstance(sys, tuple):
        num, den = sys
        sys_ctrl = ctrl.TransferFunction(num, den)
    else:
        sys_ctrl = sys
    
    # Calcular resposta em frequência
    w = np.logspace(np.log10(2*np.pi*fp/10), np.log10(2*np.pi*fs*10), 1000)
    
    # Suprimir FutureWarning do bode_plot
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore', category=FutureWarning)
        mag, phase, omega = ctrl.bode(sys_ctrl, w, plot=False)
    
    # Converter para dB
    mag_db = 20 * np.log10(mag)
    freq_hz = omega / (2 * np.pi)
    
    # Criar figura com dois subplots
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    # Magnitude
    ax1.semilogx(freq_hz, mag_db, 'b-', linewidth=2, label='H(jω)')
    ax1.axhline(-Ap, color='g', linestyle='--', label=f'Banda passante (-{Ap} dB)')
    ax1.axhline(-As, color='r', linestyle='--', label=f'Banda de corte (-{As} dB)')
    ax1.axvline(fp, color='g', linestyle=':', alpha=0.7)
    ax1.axvline(fs, color='r', linestyle=':', alpha=0.7)
    ax1.grid(True, which='both', alpha=0.3)
    ax1.set_ylabel('Magnitude (dB)', fontsize=12)
    ax1.set_title(title, fontsize=14, fontweight='bold')
    ax1.legend(loc='upper right')
    
    # Adicionar anotações
    ax1.text(fp, -Ap-2, f'fp={fp:.0f}Hz', ha='center', fontsize=9)
    ax1.text(fs, -As-2, f'fs={fs:.0f}Hz', ha='center', fontsize=9)
    
    # Fase
    ax2.semilogx(freq_hz, phase * 180/np.pi, 'b-', linewidth=2)
    ax2.axvline(fp, color='g', linestyle=':', alpha=0.7)
    ax2.axvline(fs, color='r', linestyle=':', alpha=0.7)
    ax2.grid(True, which='both', alpha=0.3)
    ax2.set_xlabel('Frequência (Hz)', fontsize=12)
    ax2.set_ylabel('Fase (graus)', fontsize=12)
    
    plt.tight_layout()
    return fig


def plot_root_locus(sys, title="Lugar das Raízes"):
    """
    Plota o lugar das raízes (root locus)
    
    Args:
        sys: Sistema (scipy.signal ou control)
        title: Título do gráfico
    """
    # Converter para sistema control se necessário
    if isinstance(sys, tuple):
        num, den = sys
        sys_ctrl = ctrl.TransferFunction(num, den)
    else:
        sys_ctrl = sys
    
    fig = plt.figure(figsize=(10, 8))
    ctrl.root_locus(sys_ctrl, grid=True)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel('Parte Real', fontsize=12)
    plt.ylabel('Parte Imaginária', fontsize=12)
    plt.grid(True, alpha=0.3)
    
    return fig


def print_poles_zeros(sys):
    """Imprime os polos e zeros da função de transferência"""
    if isinstance(sys, tuple):
        num, den = sys
        sys_ctrl = ctrl.TransferFunction(num, den)
    else:
        sys_ctrl = sys
    
    poles = ctrl.poles(sys_ctrl)
    zeros = ctrl.zeros(sys_ctrl)
    
    print("\n" + "="*50)
    print("POLOS E ZEROS")
    print("="*50)
    
    print(f"\nZeros ({len(zeros)}):")
    if len(zeros) == 0:
        print("  Nenhum zero")
    else:
        for i, z in enumerate(zeros, 1):
            if np.isreal(z):
                print(f"  z{i}: {z.real:.6f}")
            else:
                print(f"  z{i}: {z.real:.6f} + {z.imag:.6f}j")
    
    print(f"\nPolos ({len(poles)}):")
    for i, p in enumerate(poles, 1):
        if np.isreal(p):
            print(f"  p{i}: {p.real:.6f}")
        else:
            print(f"  p{i}: {p.real:.6f} + {p.imag:.6f}j")
    
    print("="*50 + "\n")


def verificar_estabilidade(sys):
    """Verifica se o sistema é estável"""
    if isinstance(sys, tuple):
        num, den = sys
        sys_ctrl = ctrl.TransferFunction(num, den)
    else:
        sys_ctrl = sys
    
    poles = ctrl.poles(sys_ctrl)
    estavel = all(p.real < 0 for p in poles)
    
    print(f"\nEstabilidade: {'ESTÁVEL' if estavel else 'INSTÁVEL'}")
    if not estavel:
        print("⚠️  AVISO: Sistema possui polos no semiplano direito!")
    
    return estavel
