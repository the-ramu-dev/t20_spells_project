import json
from pathlib import Path

def load_spells_path():
    base_path = Path(__file__).resolve().parent.parent
    json_path = base_path / 'data' / 'spells.json'
    
    with open(json_path, "r", encoding="utf-8") as json_file:
        return json.load(json_file)
    
def display_spell(spell):
    print("\n" + "="*40)
    print(f"Nome: {spell['name']}")
    print(f"Circulo: {spell['circle']}")
    print(f"Categoria: {spell['category']}")
    print(f"Escola: {spell['school']}")
    print(f"Execucao: {spell['execution']}")
    print(f"Alcance: {spell['reach']}")
    print(f"Duracao: {spell['duration']}")
    print(f"Alvo: {spell['target']}")
    print(f"Resistencia: {spell['resistance']}")
    print(f"Livro: {spell['book']}")

def show_all_spells(spells):
    for spell in spells:
        display_spell(spell)

def search_by_name(spells):
    query = input("Nome da magia para pesquisa: ").strip().lower()

    results = []
    for spell in spells:
        if query in spell['name'].lower():
            results.append(spell)

    if results:
        print(f"\n {len(results)} magia(s) achandas com a pesquisa '{query}':")
        for spell in results:
            display_spell(spell)
    else:
        print(f"\nNenhuma magia encontrada com a pesquisa '{query}'.")

def display_result(spell_filter, results_list):
    for spell_filter in sorted(results_list, key=lambda s: s["name"]):
        display_spell(spell_filter)

def filter_by_circle(spells):
    try:
        circle = int(input("Numero do Circulo: ").strip())
    except ValueError:
        print("Input invalido. Por favor, insira um numero valido.")
        return

    results = []

    for spell in spells:
        if spell.get('circle') == circle:
            results.append(spell)

    if results:
        print(f"\n {len(results)} magia(s) encontrada(s) no circulo {circle}:")
        display_result(spell, results)
    else:
        print(f"\nNenhuma magia encontrada no circulo {circle}.") 

def filter_by_category(spells):
    category = input("Categoria para filtrar: ").strip().lower()

    results = []
    for spell in spells:
        if category in spell['category'].lower():
            results.append(spell)

    if results:
        print(f"\n {len(results)} magia(s) encontrada(s) na categoria '{category}':")
        display_result(spell, results)
    else:
        print(f"\nNenhuma magia encontrada na categoria '{category}'.")

def filter_by_school(spells):
    school = input("Escola para filtrar: ").strip().lower()

    results = []
    for spell in spells:
        if school in spell['school'].lower():
            results.append(spell)

    if results:
        print(f"\n {len(results)} magia(s) encontrada(s) na escola '{school}':")
        display_result(spell, results)
    else:
        print(f"\nNenhuma magia encontrada na escola '{school}'.")

def filter_by_book(spells):
    book = input("Livro para filtrar: ").strip().lower()

    results = []
    for spell in spells:
        if book in spell['book'].lower():
            results.append(spell)

    if results:
        print(f"\n {len(results)} magia(s) encontrada(s) no livro '{book}':")
        display_result(spell, results)
    else:
        print(f"\nNenhuma magia encontrada no livro '{book}'.")

def main():
    spells = load_spells_path()
    spells = sorted(spells, key=lambda s: s["name"])

    while True:
        print("\n=== Magias de Tormenta ===")
        print("1. Mostrar todas as magias")
        print("2. Pesquisar por nome")
        print("3. Filtrar por Circulo")
        print("4. Filtrar por Categoria")
        print("5. Filtrar por Escola")
        print("6. Filtrar por Livro")
        print("7. Sair")

        choice = input("Digite sua escolha: ").strip()

        if choice == '1':
            show_all_spells(spells)
        elif choice == '2':
            search_by_name(spells)
        elif choice == '3':
            filter_by_circle(spells)
        elif choice == '4':
            filter_by_category(spells)
        elif choice == '5':
            filter_by_school(spells)
        elif choice == '6':
            filter_by_book(spells)
        elif choice == '7':
            print("Saindo do programa.")
            break
        else:
            print("Escolha invalida. Por favor, tente novamente.")

if __name__ == "__main__":
    main()