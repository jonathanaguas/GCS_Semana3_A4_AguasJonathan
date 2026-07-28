# Cambio Simulado: 2FA para administradores

|Fase|Que cambia|EC afectados|Riesgo|Validacion|
|---|---|---|---|---|
|Requisitos|Nuevo RNF seguridad|SRS|Ambiguedad|Revision|
|Diseño|Flujo 2FA|SRS,src|Diseño inconsistente|Inspeccion|
|Implementacion|Codigo autenticacion|src|Fallos acceso|Pruebas unitarias|
|Pruebas|Nuevos casos|tests|Defectos ocultos|Ejecucion|
|Despliegue|Config OTP|config|Interrupcion servicio|Checklist|
|Mantenimiento|Monitoreo|CHANGELOG|Perdida trazabilidad|Auditoria|
