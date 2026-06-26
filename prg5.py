def char_count_frame(data):
    l=len(data)
    return str(l)+"|"+data

def char_count_deframe(data):
    l,d=data.split("|",1)
    return data[:int(l)]

FLAG="#"
ESC="//"
def char_stuff(data):
    result=""
    for i in data:
        if i==FLAG or i==ESC:
            result+=ESC
        result+=i
    return FLAG+result+FLAG

def char_unstuff(data):
    data=data[1:-1]
    i=0
    result=""
    while i<len(data):
        if data[i]==ESC:
            i+=1
        result+=data[i]
        i+=1
    return result

def bit_stuff(data):
    result=""
    count=0
    for i in data:
        if i=="1":
            count+=1
            result+=i
            if count==5:
                result+="0"
                count=0
        else:
            count=0
            result+=i
    return "01111110"+result+"01111110"

def bit_unstuff(data):
    data=data[8:-8]
    result=""
    count=0
    i=0
    while i<len(data):
        if data[i]=="1":
            count+=1
            result+=data[i]
            if count==5:
                count=0
                i+=1
        else:
            result+=data[i]
            count=0
        i+=1
    return result
