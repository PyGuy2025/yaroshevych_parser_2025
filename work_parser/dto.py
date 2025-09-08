class Vacancy:
    vacancy_id: str
    title: str
    description: str

    def to_list(self):
        return [self.vacancy_id, self.title, self.description]

    def to_dict(self):
        return {
            "vacancy_id": self.vacancy_id,
            "title": self.title,
            "description": self.description,
        }
