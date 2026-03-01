from flask import Flask, render_template, request, send_file
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os

app = Flask(__name__)

PRIVATE_KEY_FILE = "private_key.pem"
PUBLIC_KEY_FILE = "public_key.pem"

# ---------- Generate / Load RSA Keys ----------
def generate_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()

    with open(PRIVATE_KEY_FILE, "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))

    with open(PUBLIC_KEY_FILE, "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ))

def load_private_key():
    with open(PRIVATE_KEY_FILE, "rb") as f:
        return serialization.load_pem_private_key(f.read(), password=None)

def load_public_key():
    with open(PUBLIC_KEY_FILE, "rb") as f:
        return serialization.load_pem_public_key(f.read())

if not os.path.exists(PRIVATE_KEY_FILE):
    generate_keys()

private_key = load_private_key()
public_key = load_public_key()

# ---------- Home ----------
@app.route("/")
def home():
    return render_template("home.html")

# ---------- Encrypt ----------
@app.route("/encrypt")
def encrypt_page():
    return render_template("encrypt.html")

@app.route("/encrypt-file", methods=["POST"])
def encrypt_file():
    file = request.files["file"]
    data = file.read()

    aes_key = os.urandom(32)
    iv = os.urandom(16)

    cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data) + encryptor.finalize()

    encrypted_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    with open("encrypted_file.enc", "wb") as f:
        f.write(ciphertext)

    with open("encrypted_key.key", "wb") as f:
        f.write(encrypted_key)

    with open("iv.iv", "wb") as f:
        f.write(iv)

    return render_template("encrypt.html", ready=True)

@app.route("/download-encrypted")
def download_encrypted():
    return send_file("encrypted_file.enc", as_attachment=True)

# ---------- Decrypt ----------
@app.route("/decrypt")
def decrypt_page():
    return render_template("decrypt.html")

@app.route("/decrypt-file", methods=["POST"])
def decrypt_file():
    enc_file = request.files["enc_file"]
    key_file = request.files["key_file"]
    iv_file = request.files["iv_file"]

    ciphertext = enc_file.read()
    encrypted_key = key_file.read()
    iv = iv_file.read()

    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    decrypted_data = decryptor.update(ciphertext) + decryptor.finalize()

    with open("decrypted_file", "wb") as f:
        f.write(decrypted_data)

    return render_template("decrypt.html", ready=True)

@app.route("/download-decrypted")
def download_decrypted():
    return send_file("decrypted_file", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)