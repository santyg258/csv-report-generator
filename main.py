import sys
from src.reader import load_csv
from src.analyzer import generate_summary
from src.reporter import generate_report


def main():
    # Podés pasar la ruta del CSV como argumento, o usa el default
    filepath = sys.argv[1] if len(sys.argv) > 1 else "data/ventas.csv"

    print(f"📂 Leyendo archivo: {filepath}")
    df = load_csv(filepath)
    print(f"✅ {len(df)} registros cargados correctamente")

    print("🔍 Analizando datos...")
    summary = generate_summary(df)

    print("📝 Generando reporte...")
    output_path = generate_report(summary)

    print(f"\n✅ ¡Reporte generado exitosamente!")
    print(f"   Guardado en: {output_path}")
    print(f"\n   💰 Total ingresos: ${summary['total_ingresos']:,.2f}")
    print(f"   🏆 Producto top:   {summary['producto_top']}")


if __name__ == "__main__":
    main()