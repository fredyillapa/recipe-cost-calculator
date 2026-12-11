import json

def cargar_json(ruta):
    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def guardar_json(ruta, datos):
    with open(ruta, 'w', encoding='utf-8') as archivo1:
        json.dump(datos, archivo1, indent=4)


class Ingrediente():
    def __init__(self, nombre, precio, cantidad, unidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.unidad = unidad

    def unit_cost(self):
        return self.precio / self.cantidad

class Receta():
    def __init__(self, nombre, ingredientes_usados, porciones):
        self.nombre = nombre
        self.ingredientes_usados = ingredientes_usados
        self.porciones = porciones

    def cost_per_ingredient(self):
        ingredients = {}
        for item, value in self.ingredientes_usados.items():
             ingredients[item.nombre] = item.unit_cost() * value
        return ingredients
            
    def portion_cost(self):
        return self.total_cost() / self.porciones

    def total_cost(self):
        total = sum(self.cost_per_ingredient().values()) 
        return total

    def __str__(self):
        out = f"{self.nombre} Cost".center(40, '-') + '\n'
        out += f"Portions: {self.porciones}\n"
        out += f"Portions Cost: {self.portion_cost():.2f}\n"
        out += f"Total Cost: {self.total_cost():.2f}"

        return out

    def detail(self):
        out = f"{self.nombre} Ingredients".center(51, '-') + '\n'
        out += f"{'Nombre':<18} | {'Cantidad':>8} | {'Unidad':<6} | {'Costo':>10}\n"
        out += '-' * 51 + '\n'
        costos = self.cost_per_ingredient()
        for ing, cant in self.ingredientes_usados.items():
            out += f"{ing.nombre:<18} | {cant:>8} | {ing.unidad:<6} | {costos[ing.nombre]:>10.2f}\n"
        out += '-' * 51 + '\n'
        out += f"Total Cost: ${self.total_cost():.2f} | Portion Cost: ${self.portion_cost():.2f}".center(51)
        return out




datos_ingredientes = cargar_json('ingredientes.json')
datos_recetas = cargar_json('recetas.json')

ingredientes = {}
for nombre, info in datos_ingredientes.items():
    ingredientes[nombre] = Ingrediente(nombre, info['precio'], info['cantidad'], info['unidad'])

recetas = {}
for nombre, info in datos_recetas.items():
    ingredientes_usados = {}
    for ing_nombre, cantidad in info['ingredientes'].items():
        objeto_ing = ingredientes[ing_nombre]
        ingredientes_usados[objeto_ing] = cantidad
    recetas[nombre] = Receta(nombre, ingredientes_usados, info['porciones'])

while True:
    print('\n1. Ver resumen de las recetas')
    print('2. Ver costos de la receta')
    print('3. Actualizar precio de ingrediente')
    print('4. Salir')
    opcion = input('Elige una opción: ').strip()

    if opcion == '1':
        for r in recetas.values():
            print(r)

    elif opcion == '2':
        print('Recetas disponibles:', ', '.join(recetas.keys()))
        recipe_name = input('Nombre de la receta: ').strip().lower()
        encontrada = None
        if recipe_name:
            for nombre in recetas:
                if recipe_name in nombre.lower():
                    encontrada = recetas[nombre]
                    break
        if encontrada:
            print(encontrada.detail())   
        else:
            print('Esa receta no existe.')

    elif opcion == '3':
        ing_name = input('Nombre del ingrediente: ').strip().lower()
        if ing_name in ingredientes:
            try:
                new_price = float(input('Precio nuevo: '))
                if new_price <= 0:
                    print('El precio debe ser mayor a 0')
                    continue
            except ValueError:
                print('Precio Inválido.')
                continue

            ingredientes[ing_name].precio = new_price
            datos_ingredientes[ing_name]['precio'] = new_price
            guardar_json('ingredientes.json', datos_ingredientes)
            print('Precio del ingrediente actualizado')
        else:
            print('Este ingrediente no existe')

    elif opcion == '4':
        print('Saliendo...')
        break

    else:
        print('Opción inválida.')
    



