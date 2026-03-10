
class Animal(object):
    def __init__(self,respira):
        self.respira = respira
        
        def __str__(self):
            return self.respira+""+self.nombre+""+str(self.edad)