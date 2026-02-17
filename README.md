# MexicoX Test API Plugin

Plugin básico para Open edX que proporciona un endpoint de health check.

## Estructura del Plugin

```
mexicox_test_api/
├── mexicox_test_api/
│   ├── __init__.py
│   ├── apps.py          # Configuración de la aplicación Django
│   ├── urls.py          # Rutas URL del plugin
│   └── views.py         # Vista de health check
├── mexicox_test_api.yml # Configuración del plugin para Tutor
└── setup.py             # Configuración del paquete Python
```

## Instalación

### Opción 1: Instalación en modo desarrollo

```bash
pip install -e /ruta/a/mexicox_test_api
```

### Opción 2: Instalación con Tutor (Open edX)

1. Copia el directorio completo a tu servidor
2. Instala el plugin:
   ```bash
   tutor plugins install mexicox_test_api
   tutor plugins enable mexicox_test_api
   tutor config save
   tutor local restart
   ```

## Uso

Una vez instalado, el endpoint estará disponible en:

```
GET /api/test/health
```

### Respuesta esperada:

```json
{
    "status": "ok",
    "service": "mexicox_test_api",
    "message": "Endpoint funcionando correctamente"
}
```

## Características

- ✅ No requiere autenticación
- ✅ No requiere permisos especiales
- ✅ Ideal para monitoreo y health checks
- ✅ Configurado automáticamente con Tutor

## Desarrollo

Para extender este plugin:

1. Agrega nuevas vistas en `views.py`
2. Registra rutas en `urls.py`
3. Actualiza las dependencias en `setup.py` si es necesario
4. Modifica la configuración en `mexicox_test_api.yml` si necesitas patches adicionales
