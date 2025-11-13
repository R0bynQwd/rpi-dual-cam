import platform
import psutil
import subprocess
import sys
import datetime
import os

# Numele fisierului de raport
REPORT_FILE = "hardware_report.txt"
SEPARATOR = "=" * 50

def get_hardware_info():
    """Colecteaza si returneaza informatii hardware de baza (CPU, RAM)."""
    info = "\n--- 1. INFORMATII HARDWARE ---\n"
    info += f"Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    info += f"Nume Gazda (Hostname): {platform.node()}\n"
    info += f"Sistem de Operare: {platform.system()} {platform.release()}\n"
    info += f"Arhitectura: {platform.machine()}\n"
    info += f"Procesor: {platform.processor()}\n"
    
    # Informații CPU
    info += f"Total Nuclee (Logice): {psutil.cpu_count(logical=True)}\n"
    
    # Informații RAM
    svmem = psutil.virtual_memory()
    ram_total_gb = svmem.total / (1024 ** 3)
    info += f"RAM Total: {ram_total_gb:.2f} GB\n"
    info += f"Procent RAM Utilizat: {svmem.percent}%\n"
    
    return info

def list_connected_cameras():
    """Ruleaza comanda 'libcamera-still --list-cameras' si returneaza output-ul."""
    info = "\n--- 2. DETALII CAMERA (libcamera) ---\n"
    try:
        # Folosim 'libcamera-still --list-cameras'
        result = subprocess.run(
            ['libcamera-still', '--list-cameras'],
            capture_output=True,
            text=True,
            timeout=10, # Limita de timp pentru comanda
            check=True
        )
        info += result.stdout if result.stdout else "Nicio camera detectata sau output gol.\n"
    except FileNotFoundError:
        info += "Eroare: Comanda 'libcamera-still' nu a fost gasita.\n"
        info += "Asigura-te ca pachetul 'libcamera-apps' este instalat (sudo apt install libcamera-apps).\n"
    except subprocess.CalledProcessError as e:
        info += f"Eroare la rularea comenzii:\n{e.stderr}\n"
    except Exception as e:
        info += f"O eroare neasteptata a aparut: {e}\n"
    return info

def ai_software_suggestions():
    """Adauga sugestii pentru biblioteci AI/CV pe Raspberry Pi."""
    info = "\n--- 3. POSIBILITATI SOFTWARE AI/CV ---\n"
    info += "Biblioteci Python recomandate pentru procesarea de imagine si AI pe Raspberry Pi:\n"
    info += "- **picamera2:** Baza moderna si rapida pentru acces direct la GPU si streaming video de la camerele Pi.\n"
    info += "- **OpenCV (cv2):** Esential pentru viziune computerizata, calibrare stereo, si procesare de imagine de baza.\n"
    info += "- **TensorFlow Lite:** Ideal pentru rularea eficienta a modelelor de Machine Learning (inferenta) pe dispozitive edge (precum CM4).\n"
    info += "- **SciPy/NumPy:** Utilizate pentru manipularea matricilor si algoritmi stiintifici (necesare adesea de OpenCV).\n"
    return info

def save_report(content):
    """Salveaza continutul raportului intr-un fisier."""
    try:
        with open(REPORT_FILE, 'w') as f:
            f.write(content)
        print(f"\n[SUCCES] Raportul hardware a fost salvat in: {os.path.abspath(REPORT_FILE)}")
    except IOError as e:
        print(f"\n[EROARE] Nu s-a putut scrie fisierul de raport: {REPORT_FILE}. Verificati permisiunile.")
        print(e)

def main():
    """Functia principala care colecteaza, afiseaza si salveaza informatiile."""
    
    # 1. Verificare dependente
    try:
        import psutil
    except ImportError:
        print(f"Eroare: Biblioteca 'psutil' nu este instalata. Te rog instaleaz-o:\n")
        print("pip install psutil")
        sys.exit(1)
        
    print(f"Se colecteaza informatiile despre sistem (CPU, RAM, Camere)...")
    
    # 2. Colectare
    hardware_info = get_hardware_info()
    camera_info = list_connected_cameras()
    ai_libs_info = ai_software_suggestions()
    
    # 3. Compilare Raport
    report_content = SEPARATOR + "\n"
    report_content += "RAPORT SISTEM RASPBERRY PI CM4\n"
    report_content += SEPARATOR + "\n"
    report_content += hardware_info
    report_content += "\n" + SEPARATOR + "\n"
    report_content += camera_info
    report_content += "\n" + SEPARATOR + "\n"
    report_content += ai_libs_info
    report_content += "\n" + SEPARATOR + "\n"

    # 4. Afisare in Consola
    print(report_content)

    # 5. Salvare
    save_report(report_content)

if __name__ == "__main__":
    main()
