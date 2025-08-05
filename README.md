# Kiflux - Landing Page

Landing page moderna y profesional para servicios de consultoría en procesos y automatizaciones empresariales.

## 🚀 Características

- **Diseño Moderno**: Interfaz limpia y profesional con animaciones suaves
- **Responsive**: Optimizada para dispositivos móviles y desktop
- **Formulario de Contacto**: Sistema de envío de mensajes con validación
- **Integración con Calendly**: Botón para agendar consultas gratuitas
- **SEO Optimizado**: Meta tags y estructura semántica
- **Performance**: Carga rápida y optimizada

## 📋 Requisitos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)

## 🛠️ Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   # Si tienes git instalado
   git clone <url-del-repositorio>
   cd landing_ggg
   ```

2. **Crear entorno virtual (recomendado)**
   ```bash
   python -m venv venv
   
   # En macOS/Linux
   source venv/bin/activate
   
   # En Windows
   venv\Scripts\activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Ejecutar la aplicación

1. **Iniciar el servidor**
   ```bash
   python app.py
   ```

2. **Abrir en el navegador**
   ```
   http://localhost:5000
   ```

## 📁 Estructura del Proyecto

```
landing_ggg/
├── app.py                 # Aplicación principal Flask
├── requirements.txt       # Dependencias de Python
├── README.md             # Este archivo
├── templates/            # Plantillas HTML
│   ├── index.html       # Página principal
│   └── agendar.html     # Página de agendar
└── static/              # Archivos estáticos
    ├── css/
    │   └── style.css    # Estilos CSS
    └── js/
        └── main.js      # JavaScript
```

## ⚙️ Configuración

### Personalizar Calendly
Edita el archivo `app.py` y cambia la URL de Calendly:

```python
# Línea 47 en app.py
calendly_url = "https://calendly.com/tu-usuario/consulta-gratuita"
```

### Personalizar Colores
Edita las variables CSS en `static/css/style.css`:

```css
:root {
    --primary-color: #2563eb;    /* Color principal */
    --primary-dark: #1d4ed8;     /* Color principal oscuro */
    --accent-color: #f59e0b;     /* Color de acento */
    /* ... más variables */
}
```

### Personalizar Contenido
Edita el archivo `templates/index.html` para cambiar:
- Textos y contenido
- Información de contacto
- Servicios ofrecidos

## 📧 Configurar Envío de Emails

Actualmente el formulario solo muestra los datos en consola. Para enviar emails reales:

1. **Instalar dependencias adicionales**
   ```bash
   pip install flask-mail
   ```

2. **Configurar en app.py**
   ```python
   from flask_mail import Mail, Message
   
   app.config['MAIL_SERVER'] = 'smtp.gmail.com'
   app.config['MAIL_PORT'] = 587
   app.config['MAIL_USE_TLS'] = True
   app.config['MAIL_USERNAME'] = 'tu-email@gmail.com'
   app.config['MAIL_PASSWORD'] = 'tu-contraseña-de-aplicación'
   
   mail = Mail(app)
   ```

## 🚀 Despliegue

### Opción 1: Heroku
1. Crear cuenta en Heroku
2. Instalar Heroku CLI
3. Crear `Procfile`:
   ```
   web: python app.py
   ```
4. Desplegar:
   ```bash
   heroku create tu-app-name
   git push heroku main
   ```

### Opción 2: VPS/Droplet
1. Subir archivos al servidor
2. Instalar dependencias
3. Usar Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

### Opción 3: PythonAnywhere
1. Crear cuenta en PythonAnywhere
2. Subir archivos
3. Configurar WSGI file
4. Activar aplicación

## 🔧 Personalización Avanzada

### Agregar Analytics
En `templates/index.html`, antes de `</head>`:
```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

### Agregar Chat en Vivo
Integrar servicios como:
- Tawk.to
- Crisp
- Intercom

### Optimizar SEO
- Agregar sitemap.xml
- Configurar robots.txt
- Optimizar meta tags
- Agregar Open Graph tags

## 🐛 Solución de Problemas

### Error: "No module named 'flask'"
```bash
pip install -r requirements.txt
```

### Error: "Address already in use"
```bash
# Cambiar puerto en app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Formulario no envía
- Verificar que JavaScript esté habilitado
- Revisar consola del navegador para errores
- Verificar que la ruta `/contacto` esté funcionando

## 📞 Soporte

Para soporte técnico o consultas sobre la implementación:
- Email: holakiflux@gmail.com
- Teléfono: +56 8565 0475

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Puedes usarlo libremente para proyectos comerciales y personales.

---

**Desarrollado con ❤️ para Kiflux** 