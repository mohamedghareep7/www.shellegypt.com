# import requests
# from bs4 import BeautifulSoup
# import csv
import pandas as pd

# all_products = []
# for pages in range(1,3) :
#     url = f'https://www.shellegypt.com/home-gym-equipment-shop?page={pages}'
#     response = requests.get(url)
#     # print(response)
#     soup = BeautifulSoup(response.text , 'html.parser')
#     # print(soup)

#     container = soup.find_all('li' , {"data-hook":"product-list-grid-item"})
#     # print(len(container))
#     for index , items in enumerate(container , start=1) :
#         description = items.find('h3' , class_="sMv0_Hx o__7DXa0i---typography-11-runningText o__7DXa0i---priority-7-primary syHtuvM FzO_a9").text
#         print(index , 'description :' , description)

        
#         price_class1 = items.find('span', {"data-hook": "price-range-from"})
#         price_class2 = items.find('span', {"data-hook": "product-item-price-to-pay"})
#         if price_class1 :
#             price = price_class1.text
#             # print('price :' , price)

#         elif price_class2:
#             price = price_class2.text
#             # print('price :' , price)
            
#         else:
#             price = 'no price found'
#             # print('price :' , price)

#         # print(repr(price))  # repr() : Representation : توضيح
#                             # بتعرض التمثيل البرمجي للقيمة، وبتوضح الرموز والمسافات الخاصة
#                             # print() مثل \n و \t و \xa0 اللي ممكن متظهرش بوضوح مع 
#                             # Web Scraping وعمليات التنظيف مفيدة في اكتشاف مشاكل النصوص أثناء 
#         price_replace = price.replace('\xa0', ' ').replace('From EGP ' , '').replace('Sale Price' , '').replace('EGP ' , '').replace(',' , '')
#         # print(type(price_replace))
#         price_float = float(price_replace)
#         # print(type(price_float))
#         print('price :' , price_float)

#         availability = items.find('span' , class_="sse8Jti sArsIWj").text
#         if availability == 'Add to Cart':
#             availability = 'available'
#             print('availability :' , availability)
#         else:
#             availability = 'Out of Stock'
#             print('availability :' , availability)

#         product_image = items.find('img').get('src')
#         print('product_image :' , product_image)

#         product_link = items.find('a').get('href')
#         print('product_link :' , product_link)

#         print('='*20)

#         dcit_product = {
#             'description' : description ,
#             'price' : price_float ,
#             'availability' : availability ,
#             'product_image' : product_image ,
#             'product_link' : product_link
#         }
#         all_products.append(dcit_product)

# header = all_products[0].keys()
# path = 'all products.csv'
# with open (path , 'w' , encoding='utf-8' , newline='') as file :
#     writer = csv.DictWriter(file , header)
#     writer.writeheader()
#     writer.writerows(all_products)

df = pd.read_csv("all products.csv") 
print(df) 
print('='*20)

# price_more5000 = df.query('price > 5000')
# print(price_more5000)

# between_price = df[df['price'].between(500,5000)]
# print(between_price)

# largest_5_price = df.nlargest(5 , 'price')
# print(largest_5_price)

# smallest_5_price = df.nsmallest(5 , 'price')
# print(smallest_5_price)

# price_more5000.to_csv('price_more5000.csv' , index=False , encoding='utf-8')
# between_price.to_csv('between_price.csv' , index=False , encoding='utf-8')
# largest_5_price.to_csv('largest_5_price.csv' , index=False , encoding='utf-8')
# smallest_5_price.to_csv('smallest_5_price.csv' , index=False , encoding='utf-8')
# ==============================

# available = df[df['availability'].isin(['available'])]
# # print(available)
# Out_of_Stock = df[df['availability'].isin(['Out of Stock'])]
# # print(Out_of_Stock)

# available.to_csv('available.csv' , index=False , encoding='utf-8')
# Out_of_Stock.to_csv('Out_of_Stock.csv' , index=False , encoding='utf-8')
# ==============================

# dumbbell = df[df['description'].str.contains('Dumbbell' , case=False , na=False)]
# # print(dumbbell)
# weight_bar = df[df['description'].str.contains('Weight|Bar' , case=False , na=False)]
# # print(weight_bar)

# dumbbell.to_csv('dumbbell.csv' , index=False , encoding='utf-8')
# weight_bar.to_csv('weight_bar.csv' , index=False , encoding='utf-8')
# ==============================

# print(df['product_link'].duplicated())
# print(df['price'].isna())
# print(df['product_link'].isna())
# print(df.isnull())
# print(df.isnull().sum())