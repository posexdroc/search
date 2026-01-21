# # simple_plane_spec.py
# import requests
# import re

# def get_specification(plane_name):
#     """Находит самолет и выводит спецификацию в консоль"""
    
#     print(f"🔍 Ищем: {plane_name}")
    
#     # 1. Поиск на сайте
#     search_url = "https://samolocik.com/"
#     params = {'s': plane_name, 'post_type': 'product'}
#     headers = {'User-Agent': 'Mozilla/5.0'}
    
#     try:
#         # 2. Получаем страницу поиска
#         response = requests.get(search_url, params=params, headers=headers, timeout=10)
#         html = response.text
        
#         # 3. Ищем ссылки на товары
#         # Вариант 1: Ищем в ul.products
#         ul_match = re.search(r'<ul[^>]*class="[^"]*products[^"]*"[^>]*>(.*?)</ul>', html, re.DOTALL | re.IGNORECASE)
        
#         product_links = []
#         if ul_match:
#             # Ищем ссылки внутри ul
#             links = re.findall(r'<a\s+href="(https://samolocik\.com/produkt/[^"]+)"[^>]*class="[^"]*woocommerce-loop-product__link[^"]*"', ul_match.group(0), re.IGNORECASE)
#             product_links.extend(links)
        
#         # Вариант 2: Ищем прямые ссылки
#         if not product_links:
#             links = re.findall(r'href="(https://samolocik\.com/produkt/[^"]+)"', html)
#             product_links = [link for link in links if '/produkt/' in link]
        
#         if not product_links:
#             print("❌ Не найдено товаров")
#             return
        
#         # 4. Берем первую ссылку
#         product_url = product_links[0]
        
#         # 5. Получаем страницу товара
#         product_response = requests.get(product_url, headers=headers, timeout=10)
#         product_html = product_response.text
        
#         # 6. Ищем спецификацию
#         spec_dict = {}
        
#         # Способ 1: Ищем по классам spec-left и spec-right
#         pattern = r'<div[^>]*class="[^"]*spec-left[^"]*"[^>]*>([^<]+)</div>\s*<div[^>]*class="[^"]*spec-right[^"]*"[^>]*>([^<]+)</div>'
#         matches = re.findall(pattern, product_html, re.IGNORECASE)
        
#         if matches:
#             for key, value in matches:
#                 spec_dict[key.strip()] = value.strip()
#         else:
#             # Способ 2: Ищем текст после "Specyfikacja"
#             spec_match = re.search(r'Specyfikacja.*?(?:</div>|</section>|</h[23]>)', product_html, re.DOTALL | re.IGNORECASE)
#             if spec_match:
#                 spec_text = spec_match.group(0)
#                 # Простой парсинг
#                 lines = spec_text.split('\n')
#                 current_key = None
                
#                 for line in lines:
#                     line = line.strip()
#                     if any(word in line for word in ['Producent', 'Model', 'Skala', 'Materiał', 'Linia', 'Podstawka', 'Stan', 'Długość', 'Szerokość', 'Malowanie']):
#                         if current_key:
#                             spec_dict[current_key] = current_value
#                         current_key = line.replace('<div>', '').replace('</div>', '').replace('<strong>', '').replace('</strong>', '').strip(': ')
#                         current_value = ''
#                     elif current_key and line and len(line) < 50:
#                         current_value = line.replace('<div>', '').replace('</div>', '').strip()
                
#                 if current_key:
#                     spec_dict[current_key] = current_value
        
#         # 7. Выводим результат
#         if spec_dict:
#             print("\n" + "="*50)
#             print("📋 ХАРАКТЕРИСТИКИ:")
#             print("="*50)
            
#             # Порядок вывода
#             order = [
#                 "Materiał wykonania",
#                 "Podstawka w zestawie", 
#                 "Producent modelu",
#                 "Stan modelu",
#                 "Skala",
#                 "Producent samolotu", 
#                 "Linia lotnicza",
#                 "Malowanie",
#                 "Model samolotu",
#                 "Długość",
#                 "Szerokość"
#             ]
            
#             # Выводим в нужном порядке
#             for field in order:
#                 if field in spec_dict:
#                     print(f"{field} - {spec_dict[field]}")
            
#             # Остальные поля
#             for key, value in spec_dict.items():
#                 if key not in order:
#                     print(f"{key} - {value}")
            
#             print("="*50)
#         else:
#             print("❌ Характеристики не найдены")
            
#     except Exception as e:
#         print(f"❌ Ошибка: {e}")

# # Запуск программы
# print("="*50)
# print("✈️  ПОИСК ХАРАКТЕРИСТИК САМОЛЕТА")
# print("="*50)

# plane_name = input("Введите название самолета: ").strip()
# if plane_name:
#     get_specification(plane_name)
# else:
#     print("❌ Не введено название")
# simple_plane_spec_loop.py
import requests
import re

def get_specification(plane_name):
    """Находит самолет и выводит спецификацию в консоль"""
    
    print(f"🔍 Ищем: {plane_name}")
    
    # 1. Поиск на сайте
    search_url = "https://samolocik.com/"
    params = {'s': plane_name, 'post_type': 'product'}
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        # 2. Получаем страницу поиска
        response = requests.get(search_url, params=params, headers=headers, timeout=10)
        html = response.text
        
        # 3. Ищем ссылки на товары
        # Вариант 1: Ищем в ul.products
        ul_match = re.search(r'<ul[^>]*class="[^"]*products[^"]*"[^>]*>(.*?)</ul>', html, re.DOTALL | re.IGNORECASE)
        
        product_links = []
        if ul_match:
            # Ищем ссылки внутри ul
            links = re.findall(r'<a\s+href="(https://samolocik\.com/produkt/[^"]+)"[^>]*class="[^"]*woocommerce-loop-product__link[^"]*"', ul_match.group(0), re.IGNORECASE)
            product_links.extend(links)
        
        # Вариант 2: Ищем прямые ссылки
        if not product_links:
            links = re.findall(r'href="(https://samolocik\.com/produkt/[^"]+)"', html)
            product_links = [link for link in links if '/produkt/' in link]
        
        if not product_links:
            print("❌ Не найдено товаров\n")
            return
        
        # 4. Берем первую ссылку
        product_url = product_links[0]
        
        # 5. Получаем страницу товара
        product_response = requests.get(product_url, headers=headers, timeout=10)
        product_html = product_response.text
        
        # 6. Ищем спецификацию
        spec_dict = {}
        
        # Способ 1: Ищем по классам spec-left и spec-right
        pattern = r'<div[^>]*class="[^"]*spec-left[^"]*"[^>]*>([^<]+)</div>\s*<div[^>]*class="[^"]*spec-right[^"]*"[^>]*>([^<]+)</div>'
        matches = re.findall(pattern, product_html, re.IGNORECASE)
        
        if matches:
            for key, value in matches:
                spec_dict[key.strip()] = value.strip()
        else:
            # Способ 2: Ищем текст после "Specyfikacja"
            spec_match = re.search(r'Specyfikacja.*?(?:</div>|</section>|</h[23]>)', product_html, re.DOTALL | re.IGNORECASE)
            if spec_match:
                spec_text = spec_match.group(0)
                # Простой парсинг
                lines = spec_text.split('\n')
                current_key = None
                
                for line in lines:
                    line = line.strip()
                    if any(word in line for word in ['Producent', 'Model', 'Skala', 'Materiał', 'Linia', 'Podstawka', 'Stan', 'Długość', 'Szerokość', 'Malowanie']):
                        if current_key:
                            spec_dict[current_key] = current_value
                        current_key = line.replace('<div>', '').replace('</div>', '').replace('<strong>', '').replace('</strong>', '').strip(': ')
                        current_value = ''
                    elif current_key and line and len(line) < 50:
                        current_value = line.replace('<div>', '').replace('</div>', '').strip()
                
                if current_key:
                    spec_dict[current_key] = current_value
        
        # 7. Выводим результат
        if spec_dict:
            print("\n" + "="*50)
            print("CHARACTERISTICS:")
            print("="*50)
            
            # Порядок вывода
            order = [
                "Materiał wykonania",
                "Podstawka w zestawie", 
                "Producent modelu",
                "Stan modelu",
                "Skala",
                "Producent samolotu", 
                "Linia lotnicza",
                "Malowanie",
                "Model samolotu",
                "Długość",
                "Szerokość"
            ]
            
            # Выводим в нужном порядке
            for field in order:
                if field in spec_dict:
                    print(f"{field} - {spec_dict[field]}")
            
            # Остальные поля
            for key, value in spec_dict.items():
                if key not in order:
                    print(f"{key} - {value}")
            
            print("="*50 + "\n")
        else:
            print("❌ Характеристики не найдены\n")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}\n")

# Запуск программы с бесконечным циклом
def main():
    print("="*50)
    print("✈️  ПОИСК ХАРАКТЕРИСТИК САМОЛЕТА")
    print("="*50)
    print("Введите 'выход' или 'exit' для завершения\n")
    
    while True:
        plane_name = input("Введите название самолета: ").strip()
        
        if not plane_name:
            continue
            
        # Проверка на выход
        if plane_name.lower() in ['выход', 'exit', 'quit', 'q']:
            print("\n👋 Программа завершена")
            break
        
        # Поиск характеристик
        get_specification(plane_name)

if __name__ == "__main__":
    main()