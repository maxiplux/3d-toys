# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
"""Spanish guide for the order folder. Run: python3 guide_es.py OUT"""
import sys
from reportlab.platypus import *
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor as H
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
D="/usr/share/fonts/truetype/dejavu/DejaVuSans"
pm.registerFont(TTFont("D",D+".ttf"));pm.registerFont(TTFont("DB",D+"-Bold.ttf"));pm.registerFontFamily("D",normal="D",bold="DB",italic="D",boldItalic="DB")
O=sys.argv[1]
b=PS("b",fontName="D",fontSize=9.6,leading=14,spaceAfter=5); h=PS("h",fontName="DB",fontSize=12.5,leading=17,spaceBefore=11,spaceAfter=5,textColor=H("#1F3A5F"))
t=PS("t",fontName="DB",fontSize=18,leading=23,spaceAfter=7); s=PS("s",parent=b,spaceAfter=0,fontSize=9,leading=12.5)
P=Paragraph; L=lambda x:P(x,b)
def num(xs): return ListFlowable([ListItem(L(x),leftIndent=18) for x in xs],bulletType="1",bulletFontName="DB",bulletFontSize=9.6,leftIndent=18)
def bul(xs): return ListFlowable([ListItem(L(x),leftIndent=14) for x in xs],bulletType="bullet",bulletFontSize=8,leftIndent=14)
def tab(rows,w):
    x=Table([[P(c,s) for c in r] for r in rows],colWidths=w,repeatRows=1)
    x.setStyle(TableStyle([("GRID",(0,0),(-1,-1),.5,H("#B8C4D2")),("BACKGROUND",(0,0),(-1,0),H("#E4ECF5")),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),3.5),("BOTTOMPADDING",(0,0),(-1,-1),4.5)]));return x
B=lambda x:f"<b>{x}</b>"
S=[P("Qué enviar para que te hagan la placa",t),
L("Envías los 4 archivos de la carpeta <b>1-PLACA-subir-a-PCBWay</b> y copias el mensaje. La empresa fabrica la placa, consigue las 20 piezas y las suelda todas. A ti te quedan <b>6 uniones de cable</b> fáciles (página 3)."),
L("Te recomiendo <b>PCBWay</b> porque puede comprar piezas de cualquier tienda y una persona revisa el pedido antes de que pagues. Escríbeles en inglés: el mensaje ya está listo."),
P("Antes de pagar",h),
bul(["<b>Pide a alguien que sepa de electrónica que mire el diseño.</b> Nadie ha fabricado ni probado esta placa. La empresa comprueba que se pueda fabricar, no que el circuito esté bien. Enséñale <b>circuit-board\\toy_car_board_schematic.pdf</b>, en la carpeta del proyecto.",
"<b>Ten el ESP32 en la mano.</b> Debe tener 38 pines, y los nombres junto a sus pines deben coincidir con los de la placa: 5V, GND, 25, 26, 27, 32 y 33. Uno de 30 pines no entra."]),
P("Cómo hacer el pedido",h),
num(["Entra en <b>pcbway.com</b>, crea tu cuenta y abre <b>PCB Instant Quote</b>, luego <b>Assembly</b>.",
"Rellena las dos tablas de la página siguiente. Lo que no aparezca ahí, déjalo como viene.",
"Pulsa <b>Calculate</b> y guarda en el carrito. Ese precio es aproximado y no incluye las piezas.",
"Sube los 4 archivos: <b>1_Gerbers.zip</b>, <b>2_BOM.xlsx</b>, <b>3_Centroid.xlsx</b> y <b>4_Assembly_drawing_and_test.pdf</b>.",
"Copia el texto de <b>5_Mensaje_para_copiar.txt</b> en la casilla de notas, o en el correo que te manden.",
"Envía el pedido a revisión. Según su ayuda, contestan con el precio completo en 1 o 2 días hábiles. <b>Se paga después de esa revisión.</b>"]),
P("Antes de aceptar el precio, comprueba",h),
bul(["Que la lista de piezas incluya <b>4 conectores 1770885</b> de Phoenix Contact <b>por cada placa montada</b>.",
"Que no hayan cambiado ninguna pieza sin decírtelo.",
"Que el total incluya montaje, piezas, envío y posibles impuestos de importación."]),
PageBreak(),P("Qué elegir en el formulario",t),
P("Montaje (Assembly)",h),
tab([[B("Casilla"),B("Elige"),B("Por qué")],
["Service mode","<b>Turnkey</b>","Ellos compran todas las piezas"],
["Board type","<b>Single pieces</b>",""],
["Assembly side(s)","<b>Top side</b>","Todo va por la cara de arriba"],
["Quantity","<b>2</b>","Una para el carrito y otra de repuesto. Si no deja poner 2, pon el mínimo que acepte"],
["Sensitive components","<b>No</b>",""],
["Accept alternatives made in China","<b>No</b>","Así te preguntan antes de cambiar una pieza"],
["Number of Unique Parts","<b>16</b>","Tipos de pieza distintos"],
["Number of SMD Parts","<b>14</b>","Por placa"],
["Number of BGA/QFP Parts","<b>0</b>",""],
["Number of Through-Hole Parts","<b>6</b>","4 conectores y 2 zócalos, por placa"],
["Function test","<b>Yes</b>","Encienden cada placa antes de enviártela; las instrucciones van en el archivo 4. Si sale caro, quítalo"],
["Firmware loading","<b>No</b>","El programa lo cargas tú en el ESP32 por USB"]],[150,95,287]),
P("Placa (PCB Specifications)",h),
tab([[B("Casilla"),B("Elige")],
["Size","<b>52 × 82 mm</b>"],["Quantity","<b>5</b>, o el mínimo que permita. Las que no se monten llegan vacías"],
["Layers","<b>2</b>"],["Material","<b>FR-4</b>"],["Thickness","<b>1.6 mm</b>"],
["Min track / spacing","<b>6/6 mil</b> (la placa usa 0.3 mm y 0.2 mm, así que sobra margen)"],
["Min hole size","<b>0.3 mm</b>"],["Solder mask / Silkscreen","<b>Green / White</b>"],
["Surface finish","<b>HASL lead free</b> (sin plomo, porque es para un juguete)"],["Finished copper","<b>1 oz</b>"]],[150,382]),
Spacer(1,8),L("Los nombres de las casillas pueden cambiar un poco en su página."),
PageBreak(),P("Lo que te queda a ti",t),
tab([[B("Soldar"),B("Uniones"),B("Cómo")],
["Interruptor","2","Un cable de 25 cm en cada patita. Cúbrelas con tubo termorretráctil"],
["Motor izquierdo","2","Alarga cada cable del motor con 15 cm de cable rígido. Cubre la unión"],
["Motor derecho","2","Igual que el izquierdo"]],[110,65,357]),
Spacer(1,8),L("Compra los motores <b>con los cables ya puestos</b> y el ESP32 <b>con los pines ya soldados</b>. En la placa no tienes que soldar nada."),
L("Lo demás se enchufa: los cables entran a presión en los conectores y el ESP32 en su zócalo. Conecta el cable negro de las pilas en − y el rojo en +. Sigue <b>build-guide.md</b> para el orden y las pruebas."),
Image("../../pictures/2_conectada.png",width=372,height=279),
P("Las piezas de plástico",h),
L("Son otro pedido y otro proceso: impresión 3D. Puedes hacerlas en tu impresora Bambu. Si prefieres encargarlas, PCBWay también imprime en PETG: usa la carpeta <b>3-PLASTICO-opcional</b>. Haz primero solo el soporte, <b>tray.stl</b>, y comprueba que la placa entra y los clips cierran."),
P("Si prefieres JLCPCB",h),
L("La carpeta <b>2-PLAN-B-solo-si-usas-JLCPCB</b> tiene los archivos en su formato. Ahí tendrás que revisar tú el dibujo de colocación, sobre todo U1, Q1, C1 y D1, y ver si tienen los conectores 1770885. No he comprobado el giro de las piezas en su sistema."),
P("Seguridad",h),
L("El carrito es para niños pequeños y nada de esto se ha probado en la realidad. Haz todas las pruebas de la guía de montaje, y que alguien con experiencia lo revise antes de dárselo.")]
def foot(c,d): c.setFont("D",7.5);c.setFillColor(H("#666666"));c.drawString(40,24,"Placa del carrito Bluetooth, versión A");c.drawRightString(572,24,f"Página {d.page}")
SimpleDocTemplate(f"{O}/0-LEE-ESTO-PRIMERO.pdf",pagesize=letter,leftMargin=40,rightMargin=40,topMargin=38,bottomMargin=42,title="Qué enviar para que te hagan la placa",author="").build(S,onFirstPage=foot,onLaterPages=foot)
open(f"{O}/1-PLACA-subir-a-PCBWay/5_Mensaje_para_copiar.txt","w",encoding="utf-8-sig",newline="\r\n").write("""Full turnkey: please make the PCB, buy all parts and solder everything, including through-hole. 2 assembled, 5 bare boards. J1-J4 = Phoenix Contact 1770885 (DigiKey 277-2079-1-ND). No substitutions for U1, Q1, F1, R1, R2, J1-J4 without my approval. Lead-free finish and solder (it is for a toy). Check direction of U1, Q1, C1, D1 against the assembly drawing (file 4, page 1); rotations are KiCad values. Do not fit an ESP32: J5 and J6 stay empty. Quote the power test (file 4, page 2) as a separate line. Send photos of the first board before shipping.
""")
