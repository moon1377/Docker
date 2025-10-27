## Captura del sitio
<img width="1919" height="1012" alt="image" src="https://github.com/user-attachments/assets/e605b352-0d51-4365-9c30-0f16f941a3a6" />

## Explicación comandos

### FROM python:3-alpine  
//Le dice a Docker que parta de una imagen base: Python 3, basada en Alpine

### WORKDIR /app
//Todo lo que se haga se hara dentro de //app

### COPY requirements.txt .
//Copia el archivo requirements.txt

### RUN pip install --no-cache-dir -r requirements.txt

### COPY . .
//Copia todo el proyecto dentro del contenedor, en /app

### EXPOSE 5000
//Indica el puerto que tendrá

### RUN adduser -D app
//Crea un nuevo usuario llamado app, -D crea el usuario sin contraseña

### USER app

### CMD ["python", "app.py"]

