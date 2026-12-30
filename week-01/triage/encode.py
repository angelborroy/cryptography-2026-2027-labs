import base64
data = b"USJ"
print(data.hex())
print(base64.b64encode(data).decode("ascii"))
print(base64.b64decode("VVNK").decode("utf-8"))
