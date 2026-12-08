from paquete_uno import modulo_uno
from paquete_uno import modulo_dos as json_utils
from paquete_dos.modulo_dos import logger, logger_w, print_colored_message
from paquete_dos.modulo_uno import DatosPokemonError


def main ():
    try:
        result = modulo_uno.obtener_datos("https://pokeapi.co/api/v2/pokemon/20")

        if result:
            print_colored_message("Datos obtenidos correctamente", color="green")
            print_colored_message(f"Nombre del Pokémon: {result['name']}", color="yellow")
            print_colored_message(f"Altura: {result['height']}", color="yellow")
            print_colored_message(f"Peso: {result['weight']}", color="yellow")

            json_utils.save_data_json(result, "data.json")

        load_data = json_utils.load_data_json("data.json")

        if load_data:
            print_colored_message("Datos cargados desde el archivo JSON correctamente", "blue")
            print_colored_message(f"URL de habilidades: {load_data['abilities'][0]['ability']['url']}", color="magenta")

        logger("La ejecución del programa ha finalizado correctamente.")
        logger_w("Advertencia: Se ha producido un error al obtener datos de la API de Pokémon.")

    except DatosPokemonError as e:
        print_colored_message(f"Error: {e}", color="red")

if __name__ == "__main__":
    main()

    