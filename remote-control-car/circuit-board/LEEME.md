# Placa del carrito Bluetooth, versión A

Placa de 52 × 82 mm, 2 capas, 1.6 mm. **Nadie la ha fabricado ni probado todavía.** Pide que alguien que sepa de electrónica la revise antes de encargarla.

## Archivos para el fabricante

**Para encargarla, usa la carpeta `ENVIAR-A-LA-EMPRESA` del proyecto.** Trae todo listo y una guía paso a paso.

- `toy_car_board_gerbers.zip`: la forma de la placa.
- `toy_car_board_BOM.csv`: las piezas, con su número de LCSC.
- `toy_car_board_CPL.csv`: dónde va cada pieza.
- `toy_car_board_schematic.pdf`: el esquema del circuito.
- `kicad/`: el proyecto para abrirla en KiCad (7 o posterior).

## Qué pedir

Pide la placa **montada**, con todas las piezas soldadas por la cara de arriba. En la vista previa del fabricante, comprueba esto antes de aceptar:

- El punto del chip U1 y el del chip Q1 coinciden con el punto dibujado en la placa.
- La marca + del condensador C1 coincide con el + dibujado.
- Los agujeros para los cables de los cuatro conectores miran hacia el borde de la placa.

El giro de las piezas en `CPL` no se ha comprobado con ningún fabricante.

## Los cuatro conectores a presión

Son Phoenix Contact **1770885**. LCSC mostraba 390 en diciembre de 2026. DigiKey tenía 7,063 en octubre de 2026, a unos $0.59 cada uno: <https://www.digikey.com/en/products/detail/phoenix-contact/1770885/2192460>. Cada placa lleva 4.

Si el fabricante de la placa no los consigue, pide la placa sin J1, J2, J3 y J4, compra los conectores aparte y suéldalos por la cara de abajo.

## Conexiones

| Conector | Qué va |
|---|---|
| BATTERY | 4 pilas AA: negro en −, rojo en + |
| SWITCH | los dos cables del interruptor |
| MOTOR L | motor izquierdo |
| MOTOR R | motor derecho |

El ESP32 va con el USB hacia los conectores. Tiene que ser un ESP-WROOM-32 de **38 pines** cuyos nombres coincidan con los impresos. Usa solo 4 pilas AA, y apaga el interruptor antes de conectar el USB.

## Primera prueba, sin el ESP32

1. Con pilas nuevas, enciende. Debe encenderse la luz verde.
2. Mide entre 5V y GND: entre 4.8 y 6.5 V.
3. Si algo se calienta, huele raro o no enciende, quita las pilas.
