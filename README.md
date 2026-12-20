📄 CV to Markdown Converter (ATS & AI Optimizer)

Herramienta de línea de comandos en Python basada en MarkItDown de Microsoft para convertir currículums en formato PDF o Word (.docx) a texto limpio en Markdown (.md).

🎯 ¿Para qué sirve este proyecto?

1. Auditoría para filtros ATS (Applicant Tracking Systems): Permite visualizar exactamente cómo los sistemas automatizados de recursos humanos extraen el texto de un CV. Ayuda a detectar columnas desordenadas, texto incrustado como imagen (no legible) o caracteres rotos antes de postularse a un empleo.
2. Optimización de prompts en IA: Al eliminar el formato pesado del PDF y conservar solo la estructura semántica, reduce el consumo de tokens al analizar o mejorar el CV con modelos como ChatGPT, Claude o Copilot.

🛠️ Tecnologías utilizadas

• Python 3.12+
• Microsoft MarkItDown (markitdown[pdf,docx])
• uv (gestión rápida de entornos virtuales y paquetes)

🚀 Instalación y uso

1. Clonar el repositorio

bash

git clone https://github.com/matiasedp-cmd/cv-ats-markdown-converter.git
cd cv-ats-markdown-converter


2. Crear y activar el entorno virtual

Usando uv (recomendado):

bash

uv venv
# En Windows:
.venv\Scripts\activate
# En Linux/macOS:
source .venv/bin/activate

3. Instalar dependencias

bash

uv pip install -r requirements.txt
(Si usás pip tradicional: pip install -r requirements.txt)

4. Ejecutar el conversor

Pasá la ruta de tu CV en PDF o Word como argumento:

bash

python converter.py mi_cv.pdf

Esto generará automáticamente un archivo mi_cv.md en la misma carpeta listo para revisar o copiar en tu IA favorita. También podés definir un nombre de salida personalizado:

bash

python converter.py mi_cv.pdf cv_limpio.md

🔍 Qué revisar en el archivo generado

• Orden de lectura: Verificá que las secciones (Experiencia, Educación, Habilidades) aparezcan en el orden lógico y no mezcladas entre columnas.
• Integridad del texto: Asegurate de que no falten datos (lo que indicaría texto guardado como imagen) y que las palabras clave no estén cortadas.