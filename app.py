


class Figure:

    FIGURES = ["квадрат", "прямокутник", "трикутник"]

    def __init__(self, figure_type, length):

        if figure_type not in self.FIGURES:
            raise ValueError("Невідомий тип фігури")

        if length <= 0:
            raise ValueError("Довжина має бути більшою за нуль")

        self.type = figure_type
        self.length = length

    
    def get_figure_type(self):
        return self.type

    
    def get_figure_length(self):
        return self.length

    
    def get_angles(self):

        if self.type == "квадрат":
            return [90, 90, 90, 90]

        elif self.type == "прямокутник":
            return [90, 90, 90, 90]

        elif self.type == "трикутник":
            return [60, 60, 60]



if __name__ == "__main__":  
    figure = Figure("квадрат", 5)

    print("Тип фігури:", figure.get_figure_type())
    print("Довжина:", figure.get_figure_length())
    print("Кути:", figure.get_angles())
