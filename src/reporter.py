from datetime import datetime
from pathlib import Path


def generate_report(summary: dict, output_dir: str = "reports") -> str:
    """
    Genera un reporte .txt formateado a partir del diccionario de métricas.
    Guarda el archivo en output_dir y retorna la ruta del archivo creado.
    """

    # Creamos la carpeta si no existe
    Path(output_dir).mkdir(exist_ok=True)

    # Nombre del archivo con timestamp para no sobreescribir
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/reporte_{timestamp}.txt"

    # Construimos el contenido del reporte
    lines = []
    lines.append("=" * 50)
    lines.append("         REPORTE DE VENTAS")
    lines.append(f"  Generado: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    lines.append("=" * 50)

    lines.append("\n📊 RESUMEN GENERAL")
    lines.append(f"  Total de ingresos:  ${summary['total_ingresos']:,.2f}")
    lines.append(f"  Total de ventas:    {summary['total_ventas']} transacciones")
    lines.append(f"  Ticket promedio:    ${summary['ticket_promedio']:,.2f}")
    lines.append(f"  Mejor día:          {summary['mejor_dia']}")
    lines.append(f"  Producto top:       {summary['producto_top']}")

    lines.append("\n📁 VENTAS POR CATEGORÍA")
    for categoria, total in summary["por_categoria"].items():
        lines.append(f"  {categoria:<20} ${total:>10,.2f}")

    lines.append("\n👤 VENTAS POR VENDEDOR")
    for vendedor, total in summary["por_vendedor"].items():
        lines.append(f"  {vendedor:<20} ${total:>10,.2f}")

    lines.append("\n" + "=" * 50)

    # Escribimos el archivo
    content = "\n".join(lines)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    return filename