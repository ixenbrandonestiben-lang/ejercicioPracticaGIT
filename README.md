# Cajero automático de práctica

Ejercicio de consola para practicar menú, funciones, validación y manejo de errores en Python. Permite consultar un saldo inicial de `$1000.00`, depositar y retirar dinero. Los cambios se mantienen solo durante la ejecución.

## Requisitos

- Python 3.8 o posterior.
- No requiere dependencias externas.

## Ejecución

```bash
python3 main.py
```

Los montos deben ser positivos y finitos. No se permiten retiros mayores al saldo disponible.

## Pruebas

```bash
python3 -m unittest -v
```
