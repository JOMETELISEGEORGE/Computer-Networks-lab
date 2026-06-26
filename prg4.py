import random

total_size=8
loss_prob=0.3
window_size=4

class Receiver:
    def __init__(self):
        self.expected=0
    def receive(self,frame):
        if frame==self.expected:
            print(f"Reciever:RECIEVER FRAME{frame}")
            self.expected+=1
            return True
        else:
            print(f"Reciever: ERROR.. expected{self.expected}")
            return False
def simulate():
    receiver=Receiver()
    base=0
    while base<total_size:
        print(f"Sender Window:{[i for i in range(base,min(base+window_size,total_size))]}")
        for i in range(base,min(base+window_size,total_size)):
            if random.random()<loss_prob:
                print(f"Sender Error ...retrying")
            success=receiver.receive(i)
            if not success:
                break
            if base<receiver.expected:
                base=receiver.expected
            else:
                print("Sender Timeout!!!")
simulate()