import re
import os

##Realiza 0xFF – ((suma de todos los bytes sin incluir el bit bandera y el campo longitud) & 0xFF).
def checkSum(trama):
    ##print(trama)
    CheckSumCorrecto = 0

    ##Elimina los bytes que no son necesarios
    subC = trama[6:len(trama)-2]
    ##print('subC:', subC)

    ##Realiza la suma de todos los bytes
    suma = 0
    for i in range(0, len(subC), 2):
        byte = int(subC[i:i+2], 16)
        ##print('byte:', byte)
        suma += byte


    operacion = 0xFF - (suma & 0xFF)
    valorCheckSum = trama[len(trama)-2:]
    valorCheckSumEntero = int(valorCheckSum, 16)

    ##print('suma:',suma)

    if operacion == valorCheckSumEntero:
        return 1
    else:
        return 0


filePath = 'Tramas_802-15-4.log'

##Revisa que exista el archivo de tramas
if os.path.exists(filePath):
    archivo = open('Tramas_802-15-4.log')
    cadena = archivo.read()

    ##Recorre las tramas dividiendo 7E, teniendo en cuenta los 7E datos
    """
    (?=...) — lookahead positivo, va a dividir justo antes de ..., sin comerselo
    (?<!7D)7E — Lookbehind negativo + literal, divide solo si 7E no esta antecedido por 7D
    """
    tramas = re.split(r'(?=(?<!7D)7E)', cadena)

    ##Elimino el primer elemento vacio, porque el primer elemento esta vacio por libreria
    del tramas[0]

    ##Elimina el \n de la ultima trama
    if tramas:
        tramas[-1] = tramas[-1].rstrip('\n')

    ##Inicilizacion de variables
    contLongitudCorrecta = 0
    contCheckSumCorrecto = 0
    contTramasConSecuenciaDeEscape = 0

    ##Programa Principal
    for i in range(0, len(tramas)):


        ##Verificacion de longitud 
        subC = tramas[i][2:6]
        byteLong = int(subC, 16)

        if tramas[i].__contains__('7D7E'):
            longitudEnBytes = (len(tramas[i]) // 2) - 5
            contTramasConSecuenciaDeEscape += 1
        else:
            longitudEnBytes = (len(tramas[i]) // 2) - 4

        if longitudEnBytes == byteLong:
            contCheckSumCorrecto += checkSum(tramas[i])
            contLongitudCorrecta += 1

    tramasConLongitudIncorrecta = len(tramas) - contLongitudCorrecta
    tramasCheckIncorrectoYLongitudCorrecto = len(tramas) - contCheckSumCorrecto - (tramasConLongitudIncorrecta)

    print('Tramas totales:',len(tramas))
    print('Tramas con longitud correcta:', contLongitudCorrecta)
    print('Tramas con longitud incorrecta:', tramasConLongitudIncorrecta)
    print('Tramas con longitud correcta y checksum correcto:', contCheckSumCorrecto)
    print('Tramas con longitud correcta checksum incorrecto:', tramasCheckIncorrectoYLongitudCorrecto)
    print('Tramas con secuencia de escape:', contTramasConSecuenciaDeEscape)
else:
   print("El archivo no existe ❌")


