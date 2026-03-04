import zmq
from time import time, sleep
from datetime import datetime

context = zmq.Context()
pub = context.socket(zmq.PUB)
pub.connect("tcp://proxy:5555")

while True:
    agora = datetime.now().strftime("%H: %M: %S")
    message = f"Horário {agora}"
    print(f"Horário: {agora}", flush=True)
    pub.send_string(message)
    sleep(1)

pub.close()
context.close()
