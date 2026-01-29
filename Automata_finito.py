import sys
import time

def main():
    print("=========================================")
    print("   SIMULADOR DE AUTÓMATA (CON PROCESO)   ")
    print("=========================================")
    print("Diagrama: q0 -> (a)-> q1, q0 -> (b)-> q2...")
    print("Estados de aceptación: q1 y q2")
    print("-----------------------------------------")
    print("Escribe 'SALIR' para cerrar el programa.")
    print("=========================================\n")

    while True:
        cadena = input(">> Ingresa una palabra para analizar: ").lower()

        if cadena == 'salir':
            print("\n¡Hasta luego!")
            break

        # 2. CONFIGURACIÓN INICIAL
        estado_actual = 'q0'
        cadena_valida = True
        
        print(f"\n📝 PROCESANDO CADENA: '{cadena}'")
        print("   " + "-" * 30)
        print(f"   🚩 Inicio en estado: [{estado_actual}]")

        # 3. RECORRIDO CON IMPRESIÓN DEL PROCESO
        paso = 1
        for caracter in cadena:
            estado_anterior = estado_actual 

            if estado_actual == 'q0':
                if caracter == 'a': estado_actual = 'q1'
                elif caracter == 'b': estado_actual = 'q2'
                else: cadena_valida = False

            elif estado_actual == 'q1':
                if caracter in ['a', 'b']: estado_actual = 'q1'
                else: cadena_valida = False

            elif estado_actual == 'q2':
                if caracter == 'b': estado_actual = 'q2'
                elif caracter == 'a': estado_actual = 'q0' 
                else: cadena_valida = False

            if cadena_valida:
                print(f"   Paso {paso}:  [{estado_anterior}] --({caracter})--> [{estado_actual}]")
                paso += 1
            else:
                print(f"   Paso {paso}:  [{estado_anterior}] --({caracter})--> ❌ ERROR (Carácter inválido)")
                break 

        print("   " + "-" * 30)

        if not cadena_valida:
            print("❌ RESULTADO: Cadena inválida (caracteres desconocidos).")
        else:
            es_aceptada = estado_actual in ['q1', 'q2']
            
            if es_aceptada:
                print(f"✅ RESULTADO: ACEPTADA (Terminó en {estado_actual})")
            else:
                print(f"🚫 RESULTADO: RECHAZADA (Terminó en {estado_actual})")
                print("   (El autómata quedó atrapado o regresó al inicio q0)")
        
        print("\n" + "="*40 + "\n")

if __name__ == "__main__":
    main()