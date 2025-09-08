import argparse
import os
import shutil
from time import sleep

from bs4 import BeautifulSoup

import settings
from request import RequestEngine
from work_parser.dto import Vacancy
from work_parser.export import ExportEngine
from work_parser.parser import ParserEngine


def create_directory():
    path = os.path.join(settings.PARENT_DIR, "data")

    try:
        shutil.rmtree(path)
    except FileNotFoundError:
        pass

    os.mkdir(path)


def main(json_mode: bool, csv_mode: bool, db_mode: bool):
    create_directory()
    current_page = settings.START_PAGE
    parser_engine = ParserEngine()
    export_engine = ExportEngine(json_mode, csv_mode, db_mode)
    request_engine = RequestEngine()

    while True:
        response = request_engine.request(
            settings.HOST + settings.JOB_PATH,
            params={"page": current_page}
        )
        cards = parser_engine.find_cards(
            BeautifulSoup(response.text)
        )
        sleep(1)

        if not cards:
            break

        result = []
        for card_id in cards:
            vacancy = Vacancy()
            vacancy.vacancy_id = card_id

            response = request_engine.request(
                settings.HOST + settings.JOB_PATH + card_id
            )
            vacancy = parser_engine.parse_vacancy(
                vacancy, BeautifulSoup(response.text)
            )

            result.append(vacancy)
            sleep(1)

        export_engine.export(result)
        current_page += 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parser for work UA")
    parser.add_argument(
        "--json", action="store_true", default=False, help="output as json"
    )
    parser.add_argument(
        "--csv", action="store_true", default=False, help="output as CSV"
    )
    parser.add_argument(
        "--db", action="store_true", default=False, help="output as JSONDB"
    )
    args = parser.parse_args()
    main(args.json, args.csv, args.db)
