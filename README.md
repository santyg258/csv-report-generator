# 📊 CSV Report Generator

Script en Python que lee un archivo CSV de ventas y genera automáticamente un reporte con métricas clave del negocio.

## ¿Para qué sirve?

Ideal para negocios que necesitan analizar sus ventas exportadas desde Excel, tiendas online o sistemas de gestión sin pagar herramientas costosas.

## Características

- ✅ Lectura y validación automática del CSV
- ✅ Cálculo de ingresos totales, ticket promedio y más
- ✅ Ranking de vendedores y categorías
- ✅ Reporte generado en segundos con timestamp
- ✅ Fácil de adaptar a cualquier estructura de datos

## Instalación

```bash
git clone https://github.com/santyg258/csv-report-generator
cd csv-report-generator
pip install -r requirements.txt
```

## Uso

```bash
python main.py                    # usa el CSV de ejemplo
python main.py ruta/a/tu.csv      # usa tu propio CSV
```

## Tecnologías

- Python 3.12
- pandas