import zmq
import time
import sys

worker = sys.argv[1]

context = zmq.Context()
socket = context.socket(zmq.REQ)

socket.connect("tcp://localhost:5555")

while True:

    print("W" + worker + " -> ENTER")
    socket.send_string("ENTER W" + worker)

    respuesta = socket.recv_string()

    print("Respuesta del servidor:", respuesta)

    if respuesta == "OK":

        print("Entrando región crítica")

        for x in range(1, 11):
            print("W" + worker + " ejecución", x)
            time.sleep(1)

        print("Saliendo región crítica")

        socket.send_string("EXIT W" + worker)
        socket.recv_string()

        break

    elif respuesta == "WAIT":

        print("Esperando permiso...")
        time.sleep(2)