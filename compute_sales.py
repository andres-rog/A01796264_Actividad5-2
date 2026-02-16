"""
Calcular ventas totales
"""
import json
import sys
import time


def load_json_file(filename):
    """Carga datos desde archivos json"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print(f"Error!: No se encontro el archivo '{filename}'.")
    except json.JSONDecodeError:
        print(f"Error!: El archivo '{filename}' no es un JSON valido.")
    except OSError as error:
        print(f"Error inesperado leyendo '{filename}': {error}")
    return None


def create_price_catalogue(product_list):
    """
    Convierte la lista de productos en un diccionario.
    """
    catalogue = {}
    for product in product_list:
        title = product.get("title")
        price = product.get("price")
        if title and price is not None:
            catalogue[title] = price
    return catalogue


def calculate_total_sales(price_catalogue, sales_record):
    """
    Calcula el costo total acumulado de las ventas.
    """
    total_cost = 0.0

    for sale in sales_record:
        product_name = sale.get("Product")
        quantity = sale.get("Quantity")

        # Si producto o cantidad esta vacio entonces lanza advertencia
        if not product_name or quantity is None:
            print(f"Advertencia: Datos incompletos en venta: {sale}")
            continue

        # Si cantidad no es numerico, entonces lanzar advertencia.
        if not isinstance(quantity, (int, float)):
            print(f"Advertencia: Cantidad inválida para '{product_name}'")
            continue

        # Busca el precio del producto para agregarlo al costo total
        if product_name in price_catalogue:
            unit_price = price_catalogue[product_name]
            cost = unit_price * quantity
            total_cost += cost
        else:
            # Si no lo encuentra entonces lanza advertencia
            print(f"Error: Producto no encontrado: '{product_name}'")

    return total_cost


def main():
    """Main principal."""
    # Se especifica el archivo de productos y de ventas
    # Ejemplo: python compute_sales.py products.json sales.json
    if len(sys.argv) != 3:
        print("Uso: python compute_sales.py products.json sales.json")
        sys.exit(1)

    price_file_path = sys.argv[1]
    sales_file_path = sys.argv[2]

    # Medir tiempo
    start_time = time.time()

    # cargar archivos
    product_list = load_json_file(price_file_path)
    sales_record = load_json_file(sales_file_path)

    if product_list and sales_record:
        price_catalogue = create_price_catalogue(product_list)
        total_sales = calculate_total_sales(price_catalogue, sales_record)

        end_time = time.time()
        elapsed_time = end_time - start_time

        # Mostrar resultado
        results = (
            f"TOTAL SALES COST\n"
            f"{'-' * 30}\n"
            f"Total Cost:     ${total_sales:,.2f}\n"
            f"Execution Time: {elapsed_time:.4f} seconds\n"
        )

        print(results)

        with open("SalesResults.txt", "w", encoding='utf-8') as file:
            file.write(results)


if __name__ == "__main__":
    main()
