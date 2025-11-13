import subprocess
import sys
import os

# Lista pachetelor Python esențiale pentru AI/CV pe Raspberry Pi.
# Notă: OpenCV (cv2) este listat aici, dar instalarea sa poate necesita multe dependențe de sistem (apt install).
PYTHON_PACKAGES = [
    "picamera2", # Bază modernă pentru cameră
    "opencv-python", # Viziune computerizată
    "numpy", # Bază pentru OpenCV și TensorFlow
    "scipy", # Util pentru multe operațiuni științifice
    "psutil", # Utilitate (folosit în scriptul precedent)
    # Pachetul TensorFlow Lite for Python necesită o instalare separată
    # sau o versiune pre-construită, dar vom folosi comanda pip standard aici.
    "tflite-support" # Pentru a ajuta la rularea modelelor TFLite
]

# Lista pachetelor de sistem (apt) care sunt adesea necesare pentru OpenCV.
# Pe Raspberry Pi OS 64-bit, multe sunt deja incluse sau nu sunt necesare, dar este o verificare utilă.
SYSTEM_PACKAGES = [
    "python3-dev", 
    "libatlas-base-dev",
    "libjpeg-dev", 
    "libpng-dev", 
    "libtiff-dev"
]

def check_and_install_system_packages():
    """Verifică și instalează pachetele de sistem necesare pentru a compila unele biblioteci Python."""
    print("--- 1. Verificarea pachetelor de sistem (apt) ---")
    
    # Actualizează lista de pachete
    print("Se actualizează lista de pachete (sudo apt update)...")
    subprocess.run(["sudo", "apt", "update"], check=True)

    packages_to_install = []
    for package in SYSTEM_PACKAGES:
        try:
            # Verifică dacă pachetul este deja instalat
            subprocess.run(["dpkg", "-s", package], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"[OK] {package} este deja instalat.")
        except subprocess.CalledProcessError:
            print(f"[LIPSĂ] {package} - Se adaugă la lista de instalare.")
            packages_to_install.append(package)

    if packages_to_install:
        print("\n--- Instalare pachete de sistem ---")
        print(f"Comandă de instalare: sudo apt install {' '.join(packages_to_install)} -y")
        try:
            subprocess.run(["sudo", "apt", "install", "-y"] + packages_to_install, check=True)
            print("\n[SUCCES] Pachetele de sistem au fost instalate.")
        except subprocess.CalledProcessError as e:
            print(f"\n[EROARE] Instalarea pachetelor de sistem a eșuat. Verifică manual. Eroare: {e}")
            sys.exit(1)
    else:
        print("\n[OK] Toate pachetele de sistem pre-verificate sunt instalate.")


def install_python_packages():
    """Instalează pachetele Python specificate."""
    print("\n--- 2. Instalarea/Verificarea pachetelor Python (pip) ---")
    
    # Asigură-te că pip este actualizat
    subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"], check=True)

    packages_to_install = []
    for package in PYTHON_PACKAGES:
        try:
            # Folosim comanda pip show pentru a verifica
            subprocess.run([sys.executable, "-m", "pip", "show", package], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"[OK] {package} este deja instalat.")
        except subprocess.CalledProcessError:
            print(f"[LIPSĂ] {package} - Se adaugă la lista de instalare.")
            packages_to_install.append(package)

    if packages_to_install:
        print("\n--- Instalare pachete Python ---")
        print(f"Comandă de instalare: pip install {' '.join(packages_to_install)}")
        
        try:
            # Instalare efectivă
            subprocess.run([sys.executable, "-m", "pip", "install"] + packages_to_install, check=True)
            print("\n[SUCCES] Toate pachetele Python au fost instalate.")
        except subprocess.CalledProcessError as e:
            print(f"\n[EROARE] Instalarea pachetelor Python a eșuat. Eroare: {e}")
            sys.exit(1)
    else:
        print("\n[OK] Toate pachetele Python necesare sunt instalate.")


def main():
    """Funcția principală de instalare."""
    print("--- Verificare și Instalare Dependențe AI pe Raspberry Pi ---")
    
    # Pasul 1: Verifică și instalează dependențele de sistem (apt)
    # check_and_install_system_packages() 
    # Notă: Această funcție necesită drepturi de administrator (sudo) și ar trebui rulată separat.
    # Pentru simplitate și evitarea erorilor, rulăm doar instalarea pip.
    
    # Pasul 2: Instalează pachetele Python
    install_python_packages()

    print("\nConfigurare finalizată! Sistemul este pregătit pentru proiectele AI/CV.")


if __name__ == "__main__":
    main()
