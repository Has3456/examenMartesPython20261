import random

# ---------------------------
# Registro y login de usuarios del sistema
# ---------------------------

def registrar_usuario(correo, contraseña):
    usuario = {}
    usuario["correo"] = correo
    usuario["contraseña"] = contraseña
    return usuario


def iniciar_sesion(correo, correo_bd, contraseña, contraseña_bd):
    for intento in range(1, 4):
        if correo == correo_bd and contraseña == contraseña_bd:
            print("😍 Login exitoso")
            return True
        else:
            intentos_restantes = 3 - intento
            if intentos_restantes > 0:
                print(f"😡 Credenciales incorrectas. Intentos restantes: {intentos_restantes}")
            else:
                print("Cuenta bloqueada temporalmente")
    return False


# ---------------------------
# Usuarios del servicio
# ---------------------------

def usuarios_servicio():
    lista = []
    nombres = ["Juan", "María", "Pedro", "Ana", "Luis", "Carla", "Jorge", "Sofía", "Diego", "Laura"]
    for i in range(10):
        usuario = {}
        usuario["id"] = i + 1
        usuario["nombre"] = nombres[i]
        usuario["documento"] = str(1000 + i)
        usuario["estrato"] = random.randint(1, 6)
        usuario["consumoEnergetico"] = []
        for _ in range(30):
            usuario["consumoEnergetico"].append(random.randint(50, 500))
        usuario["estado"] = random.choice(["ACTIVO", "SUSPENDIDO"])
        lista.append(usuario)
    return lista


def promedio_total(consumos):
    if len(consumos) == 0:
        return 0
    return sum(consumos) / len(consumos)


def mostrar_usuario(lista_usuarios):
    for u in lista_usuarios:
        promedio = promedio_total(u["consumoEnergetico"])
        print(f"ID: {u['id']} | Nombre: {u['nombre']} | Estrato: {u['estrato']} | "
              f"Estado: {u['estado']} | Promedio consumo: {promedio:.2f} KWH")


def ordenar_consumo(lista_usuarios):
    for i in range(len(lista_usuarios)):
        for j in range(i + 1, len(lista_usuarios)):
            promedio_i = promedio_total(lista_usuarios[i]["consumoEnergetico"])
            promedio_j = promedio_total(lista_usuarios[j]["consumoEnergetico"])
            if promedio_i > promedio_j:
                tmp = lista_usuarios.pop(j)
                lista_usuarios.insert(i, tmp)
    print("Usuarios ordenados por promedio de consumo (menor a mayor).")