import os
import shutil

# Copia toda la estructura de templates al nuevo proyecto
def copy_template(src, dst):
    if os.path.exists(dst):
        raise FileExistsError(f"El proyecto '{dst}' ya existe.")
    shutil.copytree(src, dst)


# Convierte archivos .tpl en archivos reales (.py, .txt, etc.)
def process_templates(project_path):
    print(f"[INFO] Procesando plantillas en: {project_path}...")
    for root, _, files in os.walk(project_path):
        for file in files:
            
            if file.endswith(".tpl"):
                old_path = os.path.join(root, file)
                new_file = file.replace(".tpl", "")
                new_path = os.path.join(root, new_file)
                
                print(f"[INFO] Procesando plantilla: {old_path} → {new_path}")
                os.rename(old_path, new_path)


# Reemplaza variables dentro de archivos
# Ejemplo: {{PROJECT_NAME}}

def replace_variables(project_path, variables):


    for root, _, files in os.walk(project_path):
        for file in files:
            file_path = os.path.join(root, file)

            # Solo procesar archivos de texto comunes
            if file.endswith((".py", ".md", ".txt")):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                for key, value in variables.items():
                    content = content.replace(f"{{{{{key}}}}}", value)

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content)

