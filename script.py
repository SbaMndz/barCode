import cv2
import zxingcpp

def leer_dni_argentino(ruta_imagen):
    # 1. Cargar la imagen del DNI
    imagen = cv2.imread(ruta_imagen)
    if imagen is None:
        return "No se pudo cargar la imagen. Verificá la ruta."

    # 2. Leer código de barras (PDF417) usando zxing-cpp
    codigos = zxingcpp.read_barcodes(imagen)

    # Filtrar o buscar específicamente PDF417 o el primer código detectado
    codigos_dni = [c for c in codigos if "PDF417" in str(c.format)]
    if not codigos_dni and codigos:
        codigos_dni = codigos

    if not codigos_dni:
        return "No se detectó ningún código de barras PDF417 en la imagen."

    # 3. Extraer el texto
    datos_crudos = codigos_dni[0].text
    
    # 4. Parsear la cadena usando el separador '@'
    campos = datos_crudos.split('@')
    
    # Dependiendo de la versión del DNI, la cantidad de campos puede variar (usualmente entre 8 y 9)
    if len(campos) < 7:
        return f"Código detectado pero el formato no parece un DNI argentino: {datos_crudos}"

    # 5. Organizar la información en un diccionario estructurado
    # Estructura típica: Trámite @ Apellidos @ Nombres @ Sexo @ DNI @ Ejemplar @ Nacimiento @ Emisión @ ...
    info_dni = {
        "Nro Trámite": campos[0].strip(),
        "Apellidos": campos[1].strip(),
        "Nombres": campos[2].strip(),
        "Sexo": campos[3].strip(),
        "Nro DNI": campos[4].strip(),
        "Ejemplar": campos[5].strip(),
        "Fecha de Nacimiento": campos[6].strip(),
    }
    
    # Agregar fecha de emisión si el string la incluye
    if len(campos) > 7:
        info_dni["Fecha de Emisión"] = campos[7].strip()

    if len(campos) > 8:
        info_dni["Otros Datos"] = campos[8].strip()

    return info_dni

# --- Ejemplo de uso ---
if __name__ == '__main__':
    resultado = leer_dni_argentino('codigo_dni_pdf417.png')

    if isinstance(resultado, dict):
        print("¡Datos escaneados con éxito!\n")
        for clave, valor in resultado.items():
            print(f"**{clave}:** {valor}")
    else:
        print(resultado)

