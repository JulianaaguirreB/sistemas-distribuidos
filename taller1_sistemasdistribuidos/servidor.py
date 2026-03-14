import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)

socket.bind("tcp://*:5555")

recurso_libre = True

print("Servidor coordinador iniciado")

while True:

    mensaje = socket.recv_string()
    print("Recibido:", mensaje)

    partes = mensaje.split()
    comando = partes[0]
    worker = partes[1]

    if comando == "ENTER":

        if recurso_libre:
            recurso_libre = False
            print("Permiso a", worker)
            socket.send_string("OK")
        else:
            print(worker, "debe esperar")
            socket.send_string("WAIT")

    elif comando == "EXIT":

        recurso_libre = True
        print(worker, "liberó recurso")
        socket.send_string("OK")