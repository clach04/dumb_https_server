Easy cert generation using https://mailvibi.github.io/selfsignedcert/
or mkcert
or in a pinch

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

