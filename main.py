from http.server import HTTPServer, SimpleHTTPRequestHandler
from jinja2 import Environment, FileSystemLoader, select_autoescape
import datetime
import pandas
import collections


def write_year(bakery_age):
    last_number = bakery_age % 10
    prelast_number = bakery_age // 10 % 10
    if 5 <= last_number <= 9 or last_number == 0:
        years = 'лет'
    elif last_number == 1:
        if prelast_number == 1:
            years = 'лет'
        else:
            years = 'год'
    elif 2 <= last_number <= 4:
        if prelast_number == 1:
            years = 'лет'
        else:
            years = 'года'
    return years


def main():
    cakes_list = pandas.read_excel('cakes3.xlsx', na_values=['N/A', 'NA'], keep_default_na=False).to_dict('records')
    dict_of_lists = collections.defaultdict(list)
    for cake in cakes_list:
        dict_of_lists[cake['Категория']].append(cake)

    now = datetime.datetime.now()

    bakery_age = now.year - 2010

    env = Environment(
        loader=FileSystemLoader('.'),
        autoescape=select_autoescape(['html', 'xml'])
    )

    template = env.get_template('template.html')

    rendered_page = template.render(
        bakery_age=bakery_age,
        years=write_year(bakery_age),
        cakes=dict_of_lists,
    )

    with open('index.html', 'w', encoding="utf8") as file:
        file.write(rendered_page)

    server = HTTPServer(('0.0.0.0', 8000), SimpleHTTPRequestHandler)
    server.serve_forever()


if __name__=="__main__":
    main()