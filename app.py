from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Inicializar la aplicación Flask
app = Flask(__name__)

# Configuración de la aplicación
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'tu_clave_secreta_aqui')

@app.route('/')
def index():
    """Ruta principal que muestra la landing page"""
    return render_template('index.html')

@app.route('/contacto', methods=['POST'])
def contacto():
    """Maneja el envío del formulario de contacto"""
    try:
        # Obtener datos del formulario
        nombre = request.form.get('nombre', '')
        email = request.form.get('email', '')
        mensaje = request.form.get('mensaje', '')
        
        # Validación básica
        if not nombre or not email:
            return jsonify({'success': False, 'message': 'Por favor completa todos los campos requeridos'})
        
        # Aquí puedes agregar lógica para enviar el email o guardar en base de datos
        # Por ahora solo simulamos el envío exitoso
        
        print(f"Nuevo contacto recibido:")
        print(f"Nombre: {nombre}")
        print(f"Email: {email}")
        print(f"Mensaje: {mensaje}")
        
        return jsonify({
            'success': True, 
            'message': '¡Gracias por contactarnos! Te responderemos pronto.'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': 'Error al procesar tu mensaje. Inténtalo de nuevo.'})

@app.route('/agendar')
def agendar():
    """Redirige a Calendly para agendar una reunión"""
    # Link de Calendly para Kiflux
    calendly_url = os.getenv('CALENDLY_URL', "https://calendly.com/holakiflux/30min?month=2025-08")
    return render_template('agendar.html', calendly_url=calendly_url)

if __name__ == '__main__':
    # Ejecutar la aplicación en modo desarrollo
    app.run(debug=True, host='0.0.0.0', port=5001)

# Para producción con Gunicorn
if __name__ == '__main__':
    app.run() 