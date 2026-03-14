Exclusión Mutua con Coordinador (ZeroMQ)
Descripción
Este programa implementa un algoritmo de exclusión mutua utilizando un coordinador centralizado, 
comúnmente estudiado en Sistemas Distribuidos.

El sistema está compuesto por:

-Un servidor coordinador (servidor.py)
-Varios procesos worker (worker.py)
-Los workers solicitan permiso al servidor para entrar a una región crítica. El servidor
 garantiza que solo un worker pueda acceder al recurso a la vez.
-La comunicación entre procesos se realiza utilizando ZeroMQ.
