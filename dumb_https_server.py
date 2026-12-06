from __future__ import print_function
import os
import ssl
import sys

is_py3 = sys.version_info >= (3,)
if is_py3:
    from http.server import HTTPServer as _HTTPServer
    from http.server import SimpleHTTPRequestHandler as _Handler
else:
    from BaseHTTPServer import HTTPServer as _HTTPServer
    from SimpleHTTPServer import SimpleHTTPRequestHandler as _Handler


cert_file = os.environ.get("CERT_FILE", "./server.pem")
key_file = os.environ.get("KEY_FILE")  # Optional if key is bundled in server.pem
listen_port = int(os.environ.get("LISTEN_PORT", 4443))
server_address = os.environ.get("SERVER_ADDRESS", "localhost")

print("https://%s:%d" % (server_address, listen_port))

httpd = _HTTPServer((server_address, listen_port), _Handler)

#if hasattr(ssl, "SSLContext"):
if hasattr(ssl, "PROTOCOL_TLS_SERVER"):
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=cert_file, keyfile=key_file)
    httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
else:
    #httpd.socket = ssl.wrap_socket(httpd.socket, certfile=cert_file, keyfile=key_file, server_side=True)
    wrap_kwargs = {"certfile": cert_file, "server_side": True}
    if key_file:
        wrap_kwargs["keyfile"] = key_file
    httpd.socket = ssl.wrap_socket(httpd.socket, **wrap_kwargs)

httpd.serve_forever()

