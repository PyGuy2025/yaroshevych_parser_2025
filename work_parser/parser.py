from bs4 import BeautifulSoup

from work_parser.dto import Vacancy


class ParserEngine:

    def parse_vacancy(self, vacancy: Vacancy,
                      page_content: BeautifulSoup) -> Vacancy:
        title = self._find_title(page_content)
        description = self._find_description(page_content)

        vacancy.title = title
        vacancy.description = description

        return vacancy

    @staticmethod
    def find_cards(page_content: BeautifulSoup) -> list:
        id_ = "pjax-jobs-list"
        job_list = page_content.find("div", {"id": id_})
        a_blocks = job_list.find_all("a")
        result = [tag["name"] for tag in a_blocks if tag.has_attr("name")]

        return result

    @staticmethod
    def _find_title(page_content: BeautifulSoup) -> str:
        title = page_content.find("h1", {"id": "h1-name"})
        return title.text

    @staticmethod
    def _find_description(page_content: BeautifulSoup) -> str:
        description = page_content.find("div", {"id": "job-description"})
        return description.text
