SEPARATOR = "<SEPARATOR>"

class TCPServer:

    def __init__(self):
        self.file_storage = {}

    def handle_command(self, command):

        parts = command.split(SEPARATOR)

        if parts[0] == "UPLOAD":
            filename = parts[1]
            content = parts[2]

            self.file_storage[filename] = content
            return "UPLOAD_SUCCESS"

        elif parts[0] == "DOWNLOAD":
            filename = parts[1]

            if filename in self.file_storage:
                return f"FOUND{SEPARATOR}{self.file_storage[filename]}"
            else:
                return "NOT_FOUND"