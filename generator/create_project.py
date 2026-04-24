import os
import sys

from generator.utils import copy_template, process_templates, replace_variables

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_PATH = os.path.join(BASE_DIR, "templates", "sap_pipeline")
BASE_PATH = os.getenv("SAP_PROJECTS_PATH", "D:/proyectos_sap")

def create_project(project_name):
    # Asegurar que la carpeta base exista
    os.makedirs(BASE_PATH, exist_ok=True)
    
    project_path = os.path.join(BASE_PATH, project_name)
    print(f"[INFO] Creando proyecto: {project_name}...")
    
    # 1. Copiar plantilla 
    copy_template(TEMPLATE_PATH, project_path) 
    
    # 2. Convertir .tpl → archivos reales
    process_templates(project_path) 
    
    # 3. Reemplazar variables
    variables = {
        "PROJECT_NAME": project_name
    }
    replace_variables(project_path, variables)
    
    print("[RESULT] Proyecto creado correctamente.") 
    print(f"[INFO] Ubicación: {project_path}")
    
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("[ERROR] Uso: python create_project.py nombre_proyecto")
        sys.exit(1)

        project_name = sys.argv[1]
        create_project(project_name)
    
    