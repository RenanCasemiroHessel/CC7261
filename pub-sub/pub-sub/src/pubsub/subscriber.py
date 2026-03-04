import zmq
from time import sleep

context = zmq.Context()
sub = context.socket(zmq.SUB)
sub.setsockopt_string(zmq.SUBSCRIBE, "Horário")
sub.connect("tcp://publisher:5555")

while True:
    message = sub.recv_string()
    print(f"Horário: {message}", flush=True)

sub.close()
context.close()
