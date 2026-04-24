import sys

from generator.create_project import create_project

def main():
    if len(sys.argv) < 2:
        print("[ERROR] Error: Debes indicar el nombre del proyecto")
        print("Uso: python create_project.py nombre_proyecto")
        sys.exit(1)


project_name = sys.argv[1]

try:
    create_project(project_name)
except Exception as e:
    print(f"[ERROR] Error al crear el proyecto: {e}")
    sys.exit(1)

if __name__ == "__main__":
    main()
