import tkinter as tk
from tkinter import filedialog
from pptx import Presentation
from pptx.util import Pt, Cm
from pptx.dml.color import RGBColor
import os

def seleccionar_archivo_pptx():
    root = tk.Tk()
    root.withdraw()
    archivo = filedialog.askopenfilename(title="Selecciona archivo PowerPoint", filetypes=[("Archivos PowerPoint", "*.pptx")])
    return archivo

def buscar_imagen_by_black():
    """Busca automáticamente la imagen BY_Black.png en la ruta especificada"""
    ruta_imagen = r"C:\Users\user\OneDrive\Documentos\Backup_Download_Laptop_M9IG1N1B\DesafioI40\DesafioI40-Dia3\BY_Black.png"
    
    if os.path.exists(ruta_imagen):
        print(f"✅ Imagen encontrada en: {ruta_imagen}")
        return ruta_imagen
    else:
        print(f"❌ No se encontró la imagen BY_Black.png en la ruta especificada:")
        print(f"   {ruta_imagen}")
        print("⚠️ Por favor, verifica que la imagen existe en esa ubicación.")
        return None

def ajustar_vessel_details(pptx_path):
    """Ajusta la posición del texto 'Vessel Details', cambia las fuentes específicas y ajusta el ancho de otros textos en la misma página"""
    prs = Presentation(pptx_path)
    
    fuentes_vessel_details = {
        'Bauer Bodoni Std': ('Raleway SemiBold', 16),
        'Brandon Grotesque Light': ('Raleway SemiBold', 16),
        'Brandon Grotesque Medium': ('Raleway SemiBold', 16)
    }
    
    for slide in prs.slides:
        vessel_details_encontrado = False
        # Primero, buscar si la slide contiene 'Vessel Details'
        for shape in slide.shapes:
            if getattr(shape, "has_text_frame", False) and shape.text_frame:
                if "Vessel Details" in shape.text_frame.text:
                    vessel_details_encontrado = True
                    print(f"✅ Encontrado texto 'Vessel Details' en posición: ({shape.left}, {shape.top})")
                    # Cambiar la coordenada vertical de Cm(18.48) a Cm(18.74)
                    if abs(shape.top - Cm(18.48)) <= Cm(0.1):
                        shape.top = Cm(18.74)
                        print(f"✅ Posición vertical ajustada de Cm(18.48) a Cm(18.74)")
                    # Aplicar cambios de fuente específicos en esta página
                    for paragraph in shape.text_frame.paragraphs:
                        for run in paragraph.runs:
                            if run.font and run.font.name:
                                for fuente_original, (fuente_nueva, tamano) in fuentes_vessel_details.items():
                                    if fuente_original in run.font.name:
                                        run.font.name = fuente_nueva
                                        run.font.size = Pt(tamano)
                                        run.font.bold = None
                                        print(f"✅ Fuente cambiada: {fuente_original} → {fuente_nueva}")
        # Si se encontró 'Vessel Details', modificar el ancho de los otros shapes de texto
        if vessel_details_encontrado:
            for shape in slide.shapes:
                if getattr(shape, "has_text_frame", False) and shape.text_frame:
                    if "Vessel Details" not in shape.text_frame.text:
                        shape.width = Cm(10.0)
                        print(f"🔄 Ancho de shape ajustado a Cm(10.0) para shape en posición: ({shape.left}, {shape.top})")
                # Aplicar cambios de fuente a todos los elementos de texto en la misma página
                if getattr(shape, "has_text_frame", False) and shape.text_frame:
                    for paragraph in shape.text_frame.paragraphs:
                        for run in paragraph.runs:
                            if run.font and run.font.name:
                                for fuente_original, (fuente_nueva, tamano) in fuentes_vessel_details.items():
                                    if fuente_original in run.font.name:
                                        run.font.name = fuente_nueva
                                        run.font.size = Pt(tamano)
                                        run.font.bold = None
    prs.save(pptx_path)
    print("✅ Ajustes de 'Vessel Details' y anchos aplicados correctamente")

def eliminar_imagen_especifica(pptx_path):
    """Elimina la imagen específica de ancho Cm(4.57) y alto Cm(0.91) en la parte superior derecha"""
    prs = Presentation(pptx_path)
    
    imagenes_eliminadas = 0
    
    for slide in prs.slides:
        shapes_a_eliminar = []
        
        for shape in slide.shapes:
            # Verificar si es una imagen con las dimensiones específicas
            if (abs(shape.width - Cm(4.20057)) <= Cm(0.1) and 
                abs(shape.height - Cm(0.91)) <= Cm(0.1) and
                abs(shape.left - Cm(24.09)) <= Cm(0.1) and
                (abs(shape.top - Cm(1)) <= Cm(0.1) or abs(shape.top - Cm(0.92)) <= Cm(0.1))):
                
                shapes_a_eliminar.append(shape)
                print(f"✅ Imagen encontrada para eliminar en posición: ({shape.left}, {shape.top})")
        
        # Eliminar las imágenes encontradas
        for shape in shapes_a_eliminar:
            slide.shapes._spTree.remove(shape._element)
            imagenes_eliminadas += 1
    
    if imagenes_eliminadas > 0:
        prs.save(pptx_path)
        print(f"✅ Se eliminaron {imagenes_eliminadas} imagen(es) específica(s)")
    else:
        print("ℹ️ No se encontraron imágenes específicas para eliminar")

def cambiar_fuentes_y_dimensiones(pptx_path, imagen_reemplazo):
    prs = Presentation(pptx_path)

    fuentes_cambiar = {
        'Bauer Bodoni Std': ('Raleway SemiBold', 16),
        'Arial Narrow': ('Raleway SemiBold', 16),
        'Brandon Grotesque Light': ('Raleway', 9),
        'Brandon Grotesque Regular': ('Raleway', 9),
        'Brandon Grotesque Medium': ('Raleway', 9)
    }

    color_a_cambiar = RGBColor(163, 28, 58)  # #A31C3A
    color_nuevo = RGBColor(0, 0, 0)  # Negro

    coordenadas_forma_1 = (Cm(24.09), Cm(1))
    coordenadas_forma_2 = (Cm(25.77), Cm(2.03))
    tolerancia = Cm(0.5)
    nueva_pos_x, nueva_pos_y = Cm(23.89), Cm(0.81)

    textos_a_ajustar = {
        "barnes-yachting.com": (Pt(9), "Raleway"),
    }

    disclaimer_text = (
        "Disclaimer: These particulars have been prepared by Barnes Yachting from information provided by the sellers and are intended as a general guide to the vessel. "
        "Barnes Yachting cannot, however, be liable for any inaccuracy. It is up to the purchaser to confirm details of concern to him by survey, inspection and/or enquiry of the seller and to ensure that the purchase contract properly reflects his concern and specific details upon which he may rely. "
        "Barnes Yachting will always advise an independent survey."
    )

    for slide in prs.slides:
        formas_a_reemplazar = []

        for shape in list(slide.shapes):
            if hasattr(shape, "text_frame") and shape.text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        if "786 453 4454" in run.text:
                            run.text = run.text.replace("786 453 4454", "305 525 9301")

        for shape in slide.shapes:
            if (
                abs(shape.left - coordenadas_forma_1[0]) <= tolerancia
                and abs(shape.top - coordenadas_forma_1[1]) <= tolerancia
            ) or (
                abs(shape.left - coordenadas_forma_2[0]) <= tolerancia
                and abs(shape.top - coordenadas_forma_2[1]) <= tolerancia
            ):
                if shape.has_text_frame and any(
                    palabra in shape.text_frame.text.upper() for palabra in ["BARNES", "YACHTING"]
                ):
                    formas_a_reemplazar.append(shape)

                if shape.shape_type == 13:  # msoPicture
                    if "Barnes" in shape.name:
                        formas_a_reemplazar.append(shape)

        if formas_a_reemplazar:
            for forma in formas_a_reemplazar:
                slide.shapes._spTree.remove(forma._element)
            slide.shapes.add_picture(imagen_reemplazo, nueva_pos_x, nueva_pos_y)

        for shape in slide.shapes:
            if hasattr(shape, "text_frame") and shape.text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        if run.font and run.font.name:
                            for fuente_original, (fuente_nueva, tamano) in fuentes_cambiar.items():
                                if fuente_original in run.font.name:
                                    run.font.name = fuente_nueva
                                    run.font.size = Pt(tamano)
                                    run.font.bold = None

                        if run.font and run.font.color:
                            try:
                                if run.font.color.rgb == color_a_cambiar:
                                    run.font.color.rgb = color_nuevo
                            except AttributeError:
                                pass

                if shape.text_frame.text == disclaimer_text:
                    for paragraph in shape.text_frame.paragraphs:
                        for run in paragraph.runs:
                            run.font.name = "Raleway"
                            run.font.size = Pt(9)

                if "barnes-yachting.com" in shape.text_frame.text:
                    for paragraph in shape.text_frame.paragraphs:
                        for run in paragraph.runs:
                            if "barnes-yachting.com" in run.text:
                                run.font.name = "Raleway"
                                run.font.size = Pt(9)
                            elif "BARNES YACHTING" in run.text:
                                run.font.name = "Raleway SemiBold"
                                run.font.size = Pt(16)

    directorio, nombre_archivo = os.path.split(pptx_path)
    nombre_sin_extension, extension = os.path.splitext(nombre_archivo)
    nuevo_nombre = f"{nombre_sin_extension} NF{extension}"
    nuevo_path = os.path.join(directorio, nuevo_nombre)

    prs.save(nuevo_path)
    print(f"✅ Archivo pptx modificado guardado como:\n{nuevo_path}")

def main():
    pptx_path = seleccionar_archivo_pptx()
    if not pptx_path:
        print("⚠️ No se seleccionó ningún archivo PowerPoint.")
        return

    imagen_path = buscar_imagen_by_black()
    if not imagen_path:
        print("⚠️ No se pudo encontrar la imagen BY_Black.png.")
        return

    # Ejecutar primero los ajustes de Vessel Details
    print("🔄 Aplicando ajustes de 'Vessel Details'...")
    ajustar_vessel_details(pptx_path)
    
    # Luego ejecutar los cambios generales de fuentes y dimensiones
    print("🔄 Aplicando cambios generales de fuentes y dimensiones...")
    cambiar_fuentes_y_dimensiones(pptx_path, imagen_path)
    
    # Finalmente, eliminar la imagen específica justo antes de terminar
    print("🔄 Eliminando imagen específica...")
    eliminar_imagen_especifica(pptx_path)

if __name__ == "__main__":
    main() 