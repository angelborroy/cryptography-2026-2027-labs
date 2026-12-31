"""A small helper to talk to a challenge server from Python.

Some servers allow only a short time for each answer, too short to copy numbers
by hand. With this helper your program reads each question and sends the answer.

    from remote import Remote
    server = Remote("94.237.53.82", 41234)   # an example: use the address that HTB shows
    text = server.read_until("> ")           # read until the question ends
    server.send_line(42)                     # send one answer
    server.read_all()                        # read what is left, then close

Every read also prints what the server sent, so you see the conversation.
"""

import socket


class Remote:
    def __init__(self, host, port, timeout=30):
        self.sock = socket.create_connection((host, port), timeout=timeout)
        self.buffer = b""

    def read_until(self, marker):
        """Read until the text `marker` arrives; return everything up to and including it."""
        marker = marker.encode()
        while marker not in self.buffer:
            data = self.sock.recv(4096)
            if not data:
                print(self.buffer.decode(errors="replace"), flush=True)
                raise ConnectionError("the server closed the connection")
            self.buffer += data
        end = self.buffer.index(marker) + len(marker)
        text, self.buffer = self.buffer[:end], self.buffer[end:]
        text = text.decode(errors="replace")
        print(text, end="", flush=True)
        return text

    def send_line(self, answer):
        """Send one answer, followed by a newline."""
        print(answer, flush=True)
        self.sock.sendall(str(answer).encode() + b"\n")

    def read_all(self):
        """Read until the server closes the connection, then close it."""
        while True:
            try:
                data = self.sock.recv(4096)
            except socket.timeout:
                break
            if not data:
                break
            self.buffer += data
        text, self.buffer = self.buffer.decode(errors="replace"), b""
        print(text, end="", flush=True)
        self.sock.close()
        return text
