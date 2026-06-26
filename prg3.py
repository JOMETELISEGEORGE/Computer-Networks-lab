import time
import random

def create_frame(data,seq):
    check_sum=sum(ord(c) for c in data)%256
    return {
        'seq':seq,
        'data':data,
        'checksum':check_sum
    }

def is_frame_valid(frame):
    cal_cs=sum(ord(c) for c in frame['data'])%256
    return cal_cs == frame['checksum']

def transmit(frames):
    i=0
    while i<len(frames):
        frame=frames[i]
        print(f"Frame{frame['seq']} is transmitting....!")
        time.sleep(1)
        corr_frame=frame.copy()
        if random.random()<0.2:
            print(f"Frame{frame['seq']} transmission failed....!")
            corr_frame['data']="???"
        if is_frame_valid(corr_frame):
            print(f"Frame{frame['data']} has been sent succesfully....!")
            print("ACK SENT.")
            i+=1
        else:
            print(f"Frame{frame['seq']} has checksum error....!")

def main():
    message="hello"
    frames=[create_frame(data,i) for i, data in enumerate(message)]
    transmit(frames)
        
if __name__=="__main__":
    main()