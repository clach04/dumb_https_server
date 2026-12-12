Easy cert generation using https://mailvibi.github.io/selfsignedcert/
or mkcert - https://github.com/filosottile/mkcert
or in a pinch openssl

    # default, really not secure in 2026 :-(
    openssl req -new -x509 -keyout server.pem -out server.pem -days 365 -nodes

    openssl req -x509 -newkey rsa:3072 -nodes -keyout $t/k -out $t/c -sha256 -days 5 -subj "/CN=localhost"
    openssl req -newkey rsa:3072 -x509 -days 365 -nodes -out cert.pem -keyout cert.pem


## Run server

Assuming openssl used above (single, combined server.pem file):

    env SERVER_ADDRESS=0.0.0.0 python3 dumb_https_server.py
    env SERVER_ADDRESS=0.0.0.0 python2 dumb_https_server.py

Separate pem files

    env SERVER_ADDRESS=0.0.0.0 CERT_FILE=mycert_certificate.pem KEY_FILE=mycert_privatekey.pem python3 dumb_https_server.py

Windows, assuming ran `mkcert localhost`

    set CERT_FILE=localhost.pem
    set KEY_FILE=localhost-key.pem
    py -3 dumb_https_server.py

# Caution

Don't put your pem files in the root of the sumb web server! ;-)

# See also

WSGI servers with the same CERT_FILE / KEY_FILE opt-in TLS behavior:
[anywsgi-py](https://github.com/clach04/anywsgi-py) (HTTPS section of its
README covers wsgiref and cheroot recipes, tested with certs generated with
[mkcert](https://github.com/filosottile/mkcert)).
