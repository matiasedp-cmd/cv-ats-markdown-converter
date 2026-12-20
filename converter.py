
import sys
from pathlib import Path

from markitdown import MarkItDown


def convert_cv_to_markdown(input_path: str, output_path: str | None = None) -> None:
    file_path = Path(input_path)
    
    if not file_path.exists():
        print(f"Error: No se encontró el archivo '{input_path}'")
        return

    md = MarkItDown()
    result = md.convert(str(file_path))

    # Si no se especifica salida, guarda con el mismo nombre y extensión .md
    out_file = Path(output_path) if output_path else file_path.with_suffix(".md")
    out_file.write_text(result.text_content, encoding="utf-8")
    
    print(f"Conversión exitosa. Archivo guardado en: {out_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python converter.py <ruta_al_cv.pdf> [salida.md]")
    else:
        input_cv = sys.argv[1]
        output_md = sys.argv[2] if len(sys.argv) > 2 else None
        convert_cv_to_markdown(input_cv, output_md)