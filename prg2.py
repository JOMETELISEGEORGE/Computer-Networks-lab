import socket

def fetch_webpage(host,path="/"):
    port=80
    request=f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as client_socket:
        client_socket.connect((host,port))
        client_socket.sendall(request.encode())
        response=b""
        while True:
            chunk=client_socket.recv(4096)
            if not chunk:
                break
            response+=chunk
    return response.decode(errors="ignore")
if __name__=="__main__":
    host="google.com"
    path="/"
    response=fetch_webpage(host,path)
    print(response)