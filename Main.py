from Controllers.Controller import Controller
from Views.Main import View
from Models.Model import Model
#System initializer
def main():
    view = View()
    model = Model()
    controller = Controller(view,model)
    controller.start()
    
if __name__ == "__main__":
    main()