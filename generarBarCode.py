from pdf417gen import encode, render_image

# 1. Completá acá los datos que querés meter en el documento
nro_tramite = "99999999999"          # 11 dígitos
apellidos = "Test"
nombres = "Usuario"
sexo = "F"                           # M, F o X
nro_dni = "999999999"
ejemplar = "A"                       # Letra del ejemplar
fecha_nacimiento = "15/05/1997"      # DD/MM/AAAA
fecha_emision = "20/11/2023"         # DD/MM/AAAA
otros_datos = "27-99999999-4"          # Habitualmente CUIL u otro código de control interno

# 2. Armar la cadena estructurada con el delimitador '@'
# Usamos .upper() porque el RENAPER guarda todo en mayúsculas sin acentos
cadena_dni = f"{nro_tramite}@{apellidos.upper()}@{nombres.upper()}@{sexo.upper()}@{nro_dni}@{ejemplar.upper()}@{fecha_nacimiento}@{fecha_emision}@{otros_datos}"

print(f"Cadena a codificar:\n{cadena_dni}\n")

# 3. Codificar el texto bajo las reglas de PDF417
# Usamos un nivel de seguridad (security_level) de 4 o 5, habitual en documentos
codigos_de_barra = encode(cadena_dni, security_level=4)

# 4. Renderizar y guardar la imagen
imagen_codigo = render_image(codigos_de_barra, scale=3)
imagen_codigo.save("codigo_dni_pdf417.png")

print("¡Código de barras PDF417 generado con éxito como 'codigo_dni_pdf417.png'!")
