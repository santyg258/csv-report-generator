import pandas as pd


def generate_summary(df: pd.DataFrame) -> dict:
    """
    Recibe el DataFrame limpio y devuelve un diccionario
    con todas las métricas del reporte.
    """

    # --- Métricas generales ---
    total_ingresos = df["total"].sum()
    total_ventas = len(df)
    ticket_promedio = df["total"].mean()

    # --- Por categoría ---
    por_categoria = (
        df.groupby("categoria")["total"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )

    # --- Por vendedor ---
    por_vendedor = (
        df.groupby("vendedor")["total"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )

    # --- Producto más vendido (por cantidad) ---
    producto_top = (
        df.groupby("producto")["cantidad"]
        .sum()
        .idxmax()
    )

    # --- Mejor día de ventas ---
    mejor_dia = (
        df.groupby("fecha")["total"]
        .sum()
        .idxmax()
        .strftime("%d/%m/%Y")  # formato legible
    )

    return {
        "total_ingresos": round(total_ingresos, 2),
        "total_ventas": total_ventas,
        "ticket_promedio": round(ticket_promedio, 2),
        "por_categoria": por_categoria,
        "por_vendedor": por_vendedor,
        "producto_top": producto_top,
        "mejor_dia": mejor_dia,
    }