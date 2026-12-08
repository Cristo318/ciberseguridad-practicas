import io
import rsa
from flask import Flask, render_template, request, send_file, flash

app = Flask(__name__)
app.secret_key = 'clave_secreta_super_segura' 

def cargar_llave_publica():
    with open("public_key.pem", "rb") as file:
        return rsa.PublicKey.load_pkcs1(file.read())

def cargar_llave_privada():
    with open("private_key.pem", "rb") as file:
        return rsa.PrivateKey.load_pkcs1(file.read())

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/firmar', methods=['POST'])
def firmar():
    if 'documento' not in request.files:
        flash('No se seleccionó ningún documento.', 'danger')
        return render_template('index.html')
    
    doc = request.files['documento']
    if doc.filename == '':
        flash('El documento está vacío.', 'danger')
        return render_template('index.html')

    try:
        document_data = doc.read()
        mi_llave_privada = cargar_llave_privada()
        firma = rsa.sign(document_data, mi_llave_privada, 'SHA-256')
        return send_file(
            io.BytesIO(firma),
            as_attachment=True,
            download_name='firma_documento.bin',
            mimetype='application/octet-stream'
        )
    except Exception as e:
        flash(f'Error al firmar: {str(e)}', 'danger')
        return render_template('index.html')

@app.route('/verificar', methods=['POST'])
def verificar():
    if 'documento' not in request.files or 'firma' not in request.files:
        flash('Faltan archivos para verificar.', 'warning')
        return render_template('index.html')

    doc = request.files['documento']
    firma_file = request.files['firma']

    if doc.filename == '' or firma_file.filename == '':
        flash('Debes subir tanto el documento como la firma.', 'warning')
        return render_template('index.html')

    try:
        document_data = doc.read()
        firma_data = firma_file.read()
        mi_llave_publica = cargar_llave_publica()
        
        rsa.verify(document_data, firma_data, mi_llave_publica)
        flash('La firma es valida, el documento es seguro.', 'success')
        
    except rsa.VerificationError:
        flash('La firma no es válida, el documento ha sido alterado.', 'danger')
    except Exception as e:
        flash(f'Error al verificar la firma: {str(e)}', 'danger')

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)