import csv
import json
import os
import sqlite3

import settings
from work_parser.dto import Vacancy


class ExportEngine:

    def __init__(self, json_mode: bool, csv_mode: bool, db_mode: bool):
        self.json_mode = json_mode
        self.csv_mode = csv_mode
        self.db_mode = db_mode

        if self.db_mode:
            self.__create_db()

    @staticmethod
    def __create_db():
        conn = sqlite3.connect(settings.DB_PATH)
        cursor = conn.cursor()

        cursor.execute(
            "CREATE TABLE vacancies (id integer, title text, description text)"
        )
        conn.close()

    def export(self, vacancies: list[Vacancy]):
        if self.json_mode:
            data = []

            if os.path.exists(settings.JSON_PATH):
                with open(
                        settings.JSON_PATH, "r", encoding="utf-8"
                ) as json_file:
                    try:
                        data = json.load(json_file)
                    except json.decoder.JSONDecodeError:
                        data = []

            data.extend([vacancy.to_dict() for vacancy in vacancies])

            with open(settings.JSON_PATH, "w") as json_file:
                json.dump(
                    data,
                    json_file,
                    indent=4,
                    ensure_ascii=False,
                )

        if self.csv_mode:
            vacancies_to_csv = [vacancy.to_dict() for vacancy in vacancies]
            if not vacancies_to_csv:
                return

            columns = vacancies_to_csv[0].keys()

            file_exists = os.path.exists(settings.CSV_PATH)

            with open(
                    settings.CSV_PATH, "a", newline="", encoding="utf-8"
            ) as csv_file:
                writer = csv.DictWriter(csv_file, columns)

                if not file_exists or os.path.getsize(settings.CSV_PATH) == 0:
                    writer.writeheader()

                writer.writerows(vacancies_to_csv)

        if self.db_mode:
            conn = sqlite3.connect(settings.DB_PATH)
            cursor = conn.cursor()

            cursor.executemany(
                "INSERT INTO vacancies VALUES (?,?,?)",
                [vacancy.to_list() for vacancy in vacancies],
            )

            conn.commit()
            conn.close()
